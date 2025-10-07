public class Main {
   public static void main (String [] args) {
   
   
   //create the head of the list
   Node head = new Node(10);
   
   //link the second node
   head.next = new Node(14);
   
   //link the third node
   head.next.next = new Node(30);
   
   //link the fourth node
   head.next.next.next = new Node (40);
   
   //print the linked list
   while (head != null) 
   {
      System.out.println(head.data + " ");
      head = head.next;
   }
   
   }
}
