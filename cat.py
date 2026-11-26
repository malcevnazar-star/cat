import random

class Cat:
    def __init__(self, name):
        self.name = name
        self.gladness = 50
        self.satiety = 50
        self.energy = 50
        self.alive = True

    def to_eat(self):
        print("Час їсти")
        self.satiety += 25
        self.energy += 5
        self.gladness += 5

    def to_sleep(self):
        print("Котик згорнувся клубочком і спить")
        self.energy += 30
        self.satiety -= 10
        self.gladness += 5

    def to_play(self):
        print("Котик ганяється за бантиком")
        self.gladness += 20
        self.energy -= 20
        self.satiety -= 15

    def to_chill(self):
        print("Котик дивиться у вікно та муркоче")
        self.gladness += 10
        self.energy += 5
        self.satiety -= 5

    def is_alive(self):
        if self.satiety <= 0:
            print("Котик занадто зголоднів і пішов шукати іншого господаря")
            self.alive = False
        elif self.energy <= 0:
            print("Котик зовсім виснажився")
            self.alive = False
        elif self.gladness <= 0:
            print("Котику стало занадто сумно")
            self.alive = False

    def end_of_day(self):
        print(f"Щастя: {self.gladness} | Ситість: {self.satiety} | Енергія: {self.energy}")

    def live(self, day):
        print(f"\n--- День {day} з життя котика на ім'я {self.name} ---")
        
        if self.satiety < 20:
            print("Котик голодний")
            self.to_eat()
        elif self.energy < 20:
            print("Котик дуже втомився")
            self.to_sleep()
        elif self.gladness < 20:
            print("Котик засумував")
            self.to_play()
        else:
            live_cube = random.randint(1, 4)
            if live_cube == 1:
                self.to_eat()
            elif live_cube == 2:
                self.to_sleep()
            elif live_cube == 3:
                self.to_play()
            elif live_cube == 4:
                self.to_chill()

        self.end_of_day()
        self.is_alive()

barsik = Cat(name="Руня")

for day in range(1, 8):
    if not barsik.alive:
        break
    barsik.live(day)
