// Constructor Overloading in action
public class CarDefaultConstructor {
    String brand;
    String color;


    // No argument constructor
    CarDefaultConstructor(){
        brand="Toyota";
        color="Red";
    }

    // Parameterized Constructor
    CarDefaultConstructor(String brand, String color){
        this.brand=brand;
        this.color=color;
    }


    public void display_info(){
        System.out.println("Brand: " + brand);
        System.out.println("Color: " + color);
    }


    public static void main(String[] args) {
        CarDefaultConstructor c1 = new CarDefaultConstructor();
        CarDefaultConstructor c2 = new CarDefaultConstructor("BMW", "Black");

        c1.display_info();
        c2.display_info();
    }

}
