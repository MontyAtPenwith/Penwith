

from ut import cmd

@cmd.debug
def c(*args, **kwargs) -> int | tuple:
    return (111,)
    


c(1, "5", ["1"], (1,"f"), s=10, f="ff", g=[1])