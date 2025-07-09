// MiniJavaParser.g4
parser grammar MiniJavaParser;

options { tokenVocab=MiniJavaLexer; }

program
    : mainClass (classDeclaration)* EOF
    ;

mainClass
    : PUBLIC CLASS identifier LBRACE
        PUBLIC STATIC VOID MAIN
        LPAREN STRINGTYPE LBRACK RBRACK identifier RPAREN
        LBRACE
            mainMethodVarDeclaration*
            statement*
        RBRACE
        varDeclaration* methodDeclaration*
      RBRACE
    ;

classDeclaration
    :(PUBLIC)? CLASS identifier (EXTENDS identifier)? LBRACE
        varDeclaration* methodDeclaration*
      RBRACE
    ;
mainMethodVarDeclaration
    : varDeclaration
    ;
varDeclaration
    : miniType identifier SEMI
    ;

methodDeclaration
    : PUBLIC miniType identifier
      LPAREN (miniType identifier (COMMA miniType identifier)*)? RPAREN
      LBRACE
        varDeclaration*
        statement*
        'return' expression SEMI
      RBRACE
    ;

miniType
    : INT LBRACK RBRACK
    | BOOLEAN
    | INT
    | identifier
    ;

statement
    : LBRACE statement* RBRACE
    | IF LPAREN expression RPAREN statement (ELSE statement)?
    | WHILE LPAREN expression RPAREN statement
    | PRINTLN LPAREN expression RPAREN SEMI
    | identifier ASSIGN expression SEMI
    | miniType identifier ASSIGN expression SEMI
    | identifier LBRACK expression RBRACK ASSIGN expression SEMI
    | FOR LPAREN (identifier ASSIGN expression)? SEMI expression? SEMI (identifier ASSIGN expression)? RPAREN statement
    | DO statement WHILE LPAREN expression RPAREN SEMI
    | BREAK SEMI
    | CONTINUE SEMI
    | expression SEMI
    ;

expression
    : expression op=(ANDAND | OROR | LT | GT | LTE | GTE | EQUAL | NOTEQUAL) expression
    | additiveExpression
    ;

additiveExpression
    : additiveExpression op=(PLUS | MINUS) multiplicativeExpression
    | multiplicativeExpression
    ;

multiplicativeExpression
    : multiplicativeExpression op=(STAR | DIV | MOD) unaryExpression
    | unaryExpression
    ;

unaryExpression
    : NOT unaryExpression
    | primaryExpression
    ;

primaryExpression
    : baseExpression (postfix)* ;

baseExpression
    : NUMBER
    | TRUE
    | FALSE
    | identifier
    | THIS
    | NEW INT LBRACK expression RBRACK
    | NEW identifier LPAREN RPAREN
    | LPAREN expression RPAREN
    ;

postfix
    : LBRACK expression RBRACK                               
    | DOT LENGTH                                             
    | DOT identifier                                        
    | DOT identifier LPAREN (expression (COMMA expression)*)? RPAREN 
    ;


identifier
    : IDENTIFIER
    ;
