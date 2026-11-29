class PetIndividual:
    def __init__(self, name, kind, hunger, energy, happiness):
        self.name = name
        self.kind = kind
        self.hunger = hunger
        self.energy = energy
        self.happiness = happiness
    
    def is_tired(self):
            if self.energy <= 49:
                return True
            else:
                return False
    
    def show_status(self):
        if self.is_tired():
            print(self.name + 'の満腹具合：' + str(self.hunger) + '、HP：' 
                  + str(self.energy) + '、楽しさ：' 
                  + str(self.happiness) + '、疲れている(;´д｀)')
        else:
            print(self.name + 'の満腹具合：' + str(self.hunger) + '、HP：' 
                              + str(self.energy) + '、楽しさ：' 
                              + str(self.happiness) 
                              + '、疲れていない٩(ᐛ )و')

    def feed(self):
        self.hunger += 20
        if self.hunger > 100:
            self.hunger = 100
        return self.hunger

    def play(self):
        self.happiness += 20
        if self.happiness > 100:
            self.happiness = 100
        self.energy -= 20
        if self.energy < 0:
            self.energy = 0
        return self.energy + self.happiness

    def sleep(self):
        self.energy = 100
        return self.energy
