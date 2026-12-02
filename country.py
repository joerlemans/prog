class Country():
    def __init__(self, name, population, area):
        self.name = name
        self.population = population
        self.area = area
    
    def is_larger(self, other: 'Country'):
        return self.area > other.area
    
    def population_density(self):
        return self.population / self.area
    
    def __str__(self):
        return f"United States of America has a population 
    ...          of 313914040 and is 9826675 square km."
        
if __name__ == '__main__':

    # stap 1
    # per land: naam, aantal mensen, opp. in vierkante kilometers
    canada = Country('Canada', 34482779, 9984670)
    print(canada.name)
    print(canada.population)
    print(canada.area)

    # stap 2
    usa = Country('United States of America', 313914040, 9826675)
    print(canada.is_larger(usa)) # geeft True

    # stap 3
    # bevolkingsdichtheid <- mensen per vierkante kilometer
    print(canada.population_density())

    # stap 4
    # definieer de __str__ method
    usa = Country('United States of America', 313914040, 9826675)
    print(usa)