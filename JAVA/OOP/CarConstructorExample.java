public class CarConstructorExample {
    String brand;
    String color;


    // Constructor
    CarConstructorExample(String brand, String color){
        this.brand = brand;
        this.color = color;
    }


    void display_info(){
        System.out.println("Brand: " + brand);
        System.out.println("Color: " + color);
    }

    public static void main(String[] args){
        CarConstructorExample car1 = new CarConstructorExample("Toyota", "Red");
        CarConstructorExample car2 = new CarConstructorExample("BMW", "Black");

        car1.display_info();
        car2.display_info();
        
    }
}
