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
        statement
      RBRACE
    ;

classDeclaration
    : CLASS identifier (EXTENDS identifier)? LBRACE
        varDeclaration* methodDeclaration*
      RBRACE
    ;

varDeclaration
    : type identifier SEMI
    ;

methodDeclaration
    : PUBLIC type identifier
      LPAREN (type identifier (COMMA type identifier)*)? RPAREN
      LBRACE
        varDeclaration*
        statement*
        'return' expression SEMI
      RBRACE
    ;

type
    : INT LBRACK RBRACK
    | BOOLEAN
    | INT
    | identifier
    ;

statement
    : LBRACE statement* RBRACE
    | IF LPAREN expression RPAREN statement ELSE statement
    | WHILE LPAREN expression RPAREN statement
    | PRINTLN LPAREN expression RPAREN SEMI
    | identifier ASSIGN expression SEMI
    | type identifier ASSIGN expression SEMI
    | identifier LBRACK expression RBRACK ASSIGN expression SEMI
    | FOR LPAREN (identifier ASSIGN expression)? SEMI expression? SEMI (identifier ASSIGN expression)? RPAREN statement
    | DO statement WHILE LPAREN expression RPAREN SEMI
    | BREAK SEMI
    | CONTINUE SEMI
    ;

expression
    : expression op=(AND | OR | LT | GT | LTE | GTE | EQUAL | NOTEQUAL | PLUS | MINUS | STAR | DIV | MOD) expression
    | expression LBRACK expression RBRACK
    | expression DOT LENGTH
    | expression DOT identifier LPAREN (expression (COMMA expression)*)? RPAREN
    | NUMBER
    | TRUE
    | FALSE
    | identifier
    | THIS
    | NEW INT LBRACK expression RBRACK
    | NEW identifier LPAREN RPAREN
    | NOT expression
    | LPAREN expression RPAREN
    ;

identifier
    : IDENTIFIER
    ;
