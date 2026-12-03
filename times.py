class Time():
    """
    >>> t = Time("10:31:00")
    >>> t2 = Time("07:24:56")
    >>> t3 = Time("15:00:00")
    >>> t4 = Time("17:54:32")
    >>> t5 = Time("00:00:30")
    >>> print(t.to_seconds())
    37860
    >>> print(t + 90)
    10:32:30
    >>> print(t - 45)
    10:30:15
    >>> print(t.next_hour())
    11:00:00
    >>> print(t2.next_hour())
    08:00:00
    >>> print(t.prev_minute())
    10:30:00
    >>> print(t2.prev_minute())
    07:23:00
    >>> print(t)
    10:31:00
    >>> print(t2)
    07:24:56
    >>> print(t + 3600)
    11:31:00
    >>> print(t + 1)
    10:31:01
    >>> print(t2 + 4)
    07:25:00
    >>> print(t5.prev_minute())
    23:59:45
    """
    
    def __init__(self, t: str) -> None:
        self.hours = t[0] + t[1]
        self.minutes = t[3] + t[4]
        self.seconds = t[6] + t[7]
    
    def __str__(self) -> str:
        return f"{self.hours}:{self.minutes}:{self.seconds}"
        
    
    def to_seconds(self) -> int:
        return int(self.hours) * 3600 + int(self.minutes) * 60 + int(self.seconds)
    
    def to_string(self, sec: int) -> str:
        if sec < 0:
            sec = 24 * 3600 + sec % (24 * 3600)
        if sec > 24 * 3600:
            sec = sec % 24 * 3600
        hour = 0
        while sec >= 3600:
            hour += 1
            sec -= 3600
        minute = 0
        while sec >= 60:
            minute += 1
            sec -= 60
        second = 0
        while sec > 0:
            second += 1
            sec -= 1
        if hour >= 24:
            hour = hour - 24
        if hour < 10:
            h = "0" + str(hour)
        else:
            h = str(hour)
        if minute < 10:
            m = "0" + str(minute)
        else:
            m = str(minute)
        if second < 10:
            s = "0" + str(second)
        else:
            s = str(second)
        return f"{h}:{m}:{s}"

    
    def __add__(self, sec: int) -> 'Time':
        return Time(self.to_string(self.to_seconds() + sec))
    
    def __sub__(self, sec: int) -> 'Time':
        return Time(self.to_string(self.to_seconds() - sec))
    
    def next_hour(self) -> 'Time':
        sec = 3600 - (self.to_seconds() % 3600)
        return Time(self.to_string(self.to_seconds() + sec))
    
    def prev_minute(self) -> 'Time':
        sec = 60 + (self.to_seconds() % 60)
        return Time(self.to_string(self.to_seconds() - sec))
        
if __name__ == '__main__':
    t = Time("10:31:00")
    print(t.to_seconds())
    print(t + 90)          # 90 seconden later
    print(t - 45)          # 45 seconden eerder
    print(t.next_hour())   # 11:00:00
    print(t.prev_minute()) # 10:30:00
    print(t)               # nog steeds 10:31:00