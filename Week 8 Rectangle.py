# Esther Paul
# CIS 261
# August 21, 2025
# Rectangle
class Rectangle:
    def __init__(self, height, width):
        self.height=height
        self.width=width

    def calculate_perimeter(self):
        perimetre=2*(self.height+self.width)
        return perimetre
        
    def calculate_area(self):
        area=self.height*self.width
        return area
    
    def print_rectangle(self):
        print("Rectangle Calculator \n")
        print(f"Height: {self.height} ")
        print(f"Width: {self.width}")
        print(f"Perimetre: {self.calculate_perimeter()}")
        print(f"Area: {self.calculate_area()}")

        # drawing a rectangle
        for i in range(self.height):
            for j in range (self.width):
                if (i==0 or i==self.height - 1 or j==0 or j==self.width - 1):

                    print("*", end=" ")
                else:
                    print(" ", end=" ")
            print(" ")
       
def main():
    rectangle_1=Rectangle(6,8)
    rectangle_1.print_rectangle()

if __name__ == "__main__":
    main()