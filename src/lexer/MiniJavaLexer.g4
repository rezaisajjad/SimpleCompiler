lexer grammar MiniJavaLexer;

@header {
from antlr4 import *
}

KEYWORD:
	'abstract'
	| 'assert'
	| 'boolean'
	| 'break'
	| 'byte'
	| 'case'
	| 'catch'
	| 'char'
	| 'class'
	| 'const'
	| 'continue'
	| 'default'
	| 'do'
	| 'double'
	| 'else'
	| 'enum'
	| 'extends'
	| 'final'
	| 'finally'
	| 'float'
	| 'for'
	| 'goto'
	| 'if'
	| 'implements'
	| 'import'
	| 'instanceof'
	| 'int'
	| 'interface'
	| 'long'
	| 'native'
	| 'new'
	| 'package'
	| 'private'
	| 'protected'
	| 'public'
	| 'return'
	| 'short'
	| 'static'
	| 'strictfp'
	| 'super'
	| 'switch'
	| 'synchronized'
	| 'this'
	| 'throw'
	| 'throws'
	| 'transient'
	| 'try'
	| 'void'
	| 'volatile'
	| 'while';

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

OPERATOR:
	'=='
	| '!='
	| '<='
	| '>='
	| '&&'
	| '||'
	| '++'
	| '--'
	| '+'
	| '-'
	| '*'
	| '/'
	| '%'
	| '='
	| '<'
	| '>'
	| '!'
	| '&'
	| '|';

SYMBOL: ';' | ',' | '.' | '(' | ')' | '{' | '}' | '[' | ']';

WHITESPACE: [ \t\r\n]+ -> skip;

UNKNOWN: .;