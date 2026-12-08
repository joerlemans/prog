class RGB():
    
    def __init__(self, red: int, green: int, blue: int) -> None:
        """
        >>> c = RGB(100, 150, 200)
        >>> print(c)
        RGB(100, 150, 200)
        """
        self.red = red
        self.green = green
        self.blue = blue
    
    def __str__(self) -> str:
        """
        >>> c = RGB(100, 150, 200)
        >>> print(c)
        RGB(100, 150, 200)
        """
        return f"RGB({self.red}, {self.green}, {self.blue})"
    
    def lighter(self, scalar: float) -> 'RGB':
        """
        >>> c = RGB(100, 150, 200)
        >>> light = c.lighter(0.2)
        >>> light.red
        131
        """
        r = round(self.red + (255 - self.red) * scalar)
        g = round(self.green + (255 - self.green) * scalar)
        b = round(self.blue + (255 - self.blue) * scalar)
        return RGB(r, g, b)
    
    def darker(self, scalar: float) -> 'RGB':
        """
        >>> c = RGB(100, 150, 200)
        >>> dark = c.darker(0.3)
        >>> dark.red
        70
        """
        r = round(self.red - self.red * scalar)
        g = round(self.green - self.green * scalar)
        b = round(self.blue - self.blue * scalar)
        return RGB(r, g, b)
    
    def invert(self) -> 'RGB':
        """
        >>> c = RGB(100, 150, 200)
        >>> inv = c.invert()
        >>> inv.red, inv.green, inv.blue
        (155, 105, 55)
        """
        r = round(255 - self.red)
        g = round(255 - self.green)
        b = round(255 - self.blue)
        return RGB(r, g ,b)
    
    def to_hex(self) -> str:
        """
        >>> c = RGB(100, 150, 200)
        >>> c.to_hex()
        '#6496c8'
        """
        r = hex(self.red).removeprefix("0x")
        g = hex(self.green).removeprefix("0x")
        b = hex(self.blue).removeprefix("0x")
        return f"#{r}{g}{b}"
        
if __name__ == '__main__':
    c = RGB(100, 150, 200)
    print(c)

    print(c.lighter(0.2))   # iets lichtere kleur
    print(c.darker(0.3))    # iets donkerdere kleur
    print(c.invert())       # omgekeerde kleur
    print(c.to_hex())       # geeft een CSS-kleur, bijvoorbeeld '#6496c8'