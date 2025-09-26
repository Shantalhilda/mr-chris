class Phone:
    def __init__(self,brand,model,storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def call(self,number):
        print(f"Calling {number} from {self.brand} phone")

    def take_photo(self):
        print(f" {self.brand} is taking a photo!!")

    def play_music(self,song):
        print(f" playing {song}  on {self.brand} phone")


phone1 = Phone("Samsung","a70",128)

phone1.call("070-5163-344")
phone1.play_music("luther")
phone1.take_photo()




