; Parity Checker

LOAD A 10
LOAD B 2

DIV A B

CMP A B

JZ even

LOAD C 1
JMP end

even:
LOAD C 0

end:
HALT