
#Below is my class where the methods are defined (the blueprint).
class Planet:
    def __init__(self, name, mass, distance_from_the_sun, moons):
        self.name = name
        self.mass = mass #kg
        self.distance_from_the_sun = distance_from_the_sun #in million km
        self.moons = moons

    def display_info(self):
        print(f'Planet: {self.name}')
        print(f'Mass: {self.mass:.2e}kg')
        print(f'Distance from the Sun: {self.distance_from_the_sun} million km')
        print(f'Moons: {', '.join(self.moons) if self.moons else 'None'}')

    def get_mass(self):
        return f'{self.name} has a mass of {self.mass:.2e}kg.'

    def get_moon_count(self):
        return f'{self.name} has {len(self.moons)} moon(s).'
    
    def get_distance_from_the_sun(self):
        return f'{self.name} is {self.distance_from_the_sun} million km from the sun.'
    


#Below is my dictionary where the data relating to each planet is stored.
solar_system = {
    'Mercury': Planet('Mercury', 3.30e23, 57.9, []),
    'Venus': Planet('Venus', 4.87e24, 108.2, []),
    'Earth': Planet('Earth', 5.97e24, 149.6, ['Moon']),
    'Mars': Planet('Mars', 6.42e23, 227.9, ['Phobos', 'Deimos']),
    'Jupiter': Planet('Jupiter', 1.90e27, 778.3, ['Io', 'Europa', 'Ganymede', 'Callisto']),
    'Saturn': Planet('Saturn', 5.68e26, 1427.0, ['Titan', 'Enceladus', 'Mimas']),
    'Uranus': Planet('Uranus', 8.68e25, 2871.0, ['Titania', 'Oberon', 'Umbriel']),
    'Neptune': Planet('Neptune', 1.02e26, 4497.1, ['Triton', 'Nereid'])}


#Below is my test.
assert solar_system['Jupiter'].get_distance_from_the_sun()=='Jupiter is 778.3 million km from the sun.', "Jupiter's distance test has failed."


#Below handles the user input.
def answer_query(query):
    query = query.lower()
    found_planet = None

    for name in solar_system:
        if name.lower() in query:
            found_planet = solar_system[name]
            break

    if 'everything' in query and found_planet:
        found_planet.display_info()

    elif ('mass' in query or 'massive' in query) and found_planet:
        print(found_planet.get_mass())

    elif ('moon' in query or 'moons' in query) and 'how many' in query and found_planet:
        print(found_planet.get_moon_count())

    elif 'sun' in query and found_planet:
        print(found_planet.get_distance_from_the_sun())    

    elif 'is pluto' in query:
        print('Pluto is not in the list of planets.')

    else:
        print('Please include a planet from the solar system with a valid question!')


#Below gets the input and gives the output.
user_question = input()
answer_query(user_question)
