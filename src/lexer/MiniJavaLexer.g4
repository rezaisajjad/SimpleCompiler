lexer grammar MiniJavaLexer;

@header {
from antlr4 import *
}
PRINTLN       : 'System.out.println';
ABSTRACT      : 'abstract';
ASSERT        : 'assert';
BOOLEAN       : 'boolean';
BREAK         : 'break';
BYTE          : 'byte';
CASE          : 'case';
CATCH         : 'catch';
CHARTYPE      : 'char';
CLASS         : 'class';
CONST         : 'const';
CONTINUE      : 'continue';
DEFAULT       : 'default';
DO            : 'do';
DOUBLE        : 'double';
ELSE          : 'else';
ENUM          : 'enum';
EXTENDS       : 'extends';
FINAL         : 'final';
FINALLY       : 'finally';
FLOAT         : 'float';
FOR           : 'for';
GOTO          : 'goto';
IF            : 'if';
IMPLEMENTS    : 'implements';
IMPORT        : 'import';
INSTANCEOF    : 'instanceof';
INT           : 'int';
INTERFACE     : 'interface';
LONG          : 'long';
NATIVE        : 'native';
NEW           : 'new';
PACKAGE       : 'package';
PRIVATE       : 'private';
PROTECTED     : 'protected';
PUBLIC        : 'public';
RETURN        : 'return';
SHORT         : 'short';
STATIC        : 'static';
STRICTFP      : 'strictfp';
SUPER         : 'super';
SWITCH        : 'switch';
SYNCHRONIZED  : 'synchronized';
THIS          : 'this';
THROW         : 'throw';
THROWS        : 'throws';
TRANSIENT     : 'transient';
TRY           : 'try';
VOID          : 'void';
VOLATILE      : 'volatile';
WHILE         : 'while';
MAIN  		  : 'main';
LENGTH        : 'length';
TRUE          : 'true;';
FALSE         : 'false';
STRINGTYPE        : 'String';


LINE_COMMENT: '//' ~[\r\n]* -> skip;

BLOCK_COMMENT: '/*' .*? '*/' -> skip;

STRING: '"' (ESC_SEQ | ~["\\\r\n])* '"';

CHAR: '\'' (ESC_SEQ | ~['\\\r\n]) '\'';

fragment ESC_SEQ: '\\' [btnfr"'\\];

ANNOTATION: '@' IDENTIFIER;

HEX_NUMBER: '0' [xX] [0-9a-fA-F]+;

BINARY_NUMBER: '0' [bB] [01]+;

NUMBER: [0-9]+ ('.' [0-9]+)?;

IDENTIFIER: [a-zA-Z_][a-zA-Z0-9_]*;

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

UNKNOWN: .;