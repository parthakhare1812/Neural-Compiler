; Fibonacci Sequence Generator

LOAD A 1
LOAD B 1

loop:

ADD A B
MOV C A

MOV A B
MOV B C

CMP A B

JNZ loop

HALT