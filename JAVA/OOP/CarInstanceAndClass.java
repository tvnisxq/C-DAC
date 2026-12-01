public class CarInstanceAndClass {
    // Instance variables
    String brand;
    String color;

    // Class Variables
    static String company = "Toyota Motors";

    CarInstanceAndClass(String brand, String color){
        this.brand=brand;
        this.color=color;
    }

    void displayInfo(){
        System.out.println("Brand:" + brand);
        System.out.println("Color:" + color);
        System.out.println("Company:" + company);
    }

    public static void main(String[] args) {
        CarInstanceAndClass c1 = new CarInstanceAndClass("Camry", "Black");
        CarInstanceAndClass c2 = new CarInstanceAndClass("AE86", "White");
    
        c1.displayInfo();
        System.out.println();
        c2.displayInfo();
    
    }


}
