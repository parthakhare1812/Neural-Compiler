; Prime Number Checker

LOAD A 17
LOAD B 2

loop:

CMP B A

JZ prime

DIV A B

CMP A B

JZ not_prime

INC B

JMP loop

prime:
LOAD C 1
HALT

not_prime:
LOAD C 0
HALT