import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int nombre = scanner.nextInt();
        System.out.println("Hello Mr:");
        System.out.print(nombre);
        scanner.close();
    }
}
