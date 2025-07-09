lexer grammar MiniJavaLexer;

@header {
from antlr4 import *
}
PRINTLN       : 'System.out.println';
BOOLEAN       : 'boolean';
BREAK         : 'break';
CLASS         : 'class';
CONTINUE      : 'continue';
DO            : 'do';
ELSE          : 'else';
EXTENDS       : 'extends';
FOR           : 'for';
IF            : 'if';
INT           : 'int';
NEW           : 'new';
PRIVATE       : 'private';
PUBLIC        : 'public';
RETURN        : 'return';
STATIC        : 'static';
THIS          : 'this';
VOID          : 'void';
WHILE         : 'while';
LENGTH        : 'length';
TRUE          : 'true';
FALSE         : 'false';
STRINGTYPE    : 'String';
SUPER         : 'super';





EQUAL        : '==';
NOTEQUAL     : '!=';
LTE          : '<=';
GTE          : '>=';
ANDAND       : '&&';
OROR         : '||';
INC          : '++';
DEC          : '--';
PLUS         : '+';
MINUS        : '-';
STAR         : '*';
DIV          : '/';
MOD          : '%';
ASSIGN       : '=';
LT           : '<';
GT           : '>';
NOT          : '!';
AND          : '&';
OR           : '|';


SEMI      : ';';
COMMA     : ',';
DOT       : '.';
LPAREN    : '(';
RPAREN    : ')';
LBRACE    : '{';
RBRACE    : '}';
LBRACK    : '[';
RBRACK    : ']';

WHITESPACE: [ \t\r\n]+ -> skip;
LINE_COMMENT: '//' ~[\r\n]* -> skip;

BLOCK_COMMENT: '/*' .*? '*/' -> skip;

NUMBER: [0-9]+ ('.' [0-9]+)?;

IDENTIFIER: [a-zA-Z_][a-zA-Z0-9_]*;
UNKNOWN: .;