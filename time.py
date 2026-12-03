class Time():
    
    def __init__(self, t: str) -> None:
        self.h = t[0] + t[1]
        self.m = t[3] + t[4]
        self.s = t[6] + t[7]
    
    def to_seconds(self) -> int:
        return self.hours * 3600 + self.minutes * 60 + self.seconds
    
    def __add__(self, sec: int):
        while sec > 60:
            sec - 60
        
if __name__ == '__main__':
    t = Time("10:31:00")
    print(t + 90)          # 90 seconden later
    print(t - 45)          # 45 seconden eerder
    print(t.next_hour())   # 11:00:00
    print(t.prev_minute()) # 10:30:00
    print(t)               # nog steeds 10:31:00