public class myQueue
{

   private String [] q; //holds queue elements
   private int front; //next item to be removed
   private int rear; //next item to be filled
   private int size; //number of elements in q currently
   private final int capacity; //number of storage elements in q
   
   
   //constructor to define queue
   myQueue(int capacity)
   {
      this.capacity = capacity;
      q = new String[capacity];
      front = 0;
      rear = 0;
      ;
      size = 0;
   }
   
   public int capacity()
   {
      return q.length;
   }
   
   //print the queue
   public void printQueue()
   {
      for (int i = 0; i < size; i++)
      {
         System.out.println(q[i]);
      }
   }
   
   //check whether or not the queue is full
   public boolean isFull()
   {
      return size == capacity;
   }
   
   public boolean isEmpty()
   {
      return size == 0;
   }
   
   // add elements to the queue
   public void enqueue (String s)
   {
      //ensure the queue is not full
      if (isFull()) throw new IllegalStateException("Queue is full");
      //otherwise add the element s
      q[rear] = s;
      rear = (rear + 1) % q.length;
      size++;
   }
   
   //renove elements from the queue
   public String dequeue()
   {
      //ensure the queue is not empty
      if (isEmpty()) throw new IllegalStateException("Queue is empty");
      //otherwise remove the first element
      String element = q[front];
      front = (front + 1) % q.length;
      size--;
      return element;
   }
   
   //access the top most element
   public String peek()
   {
      //ensure the queue is not empty
      if(isEmpty()) throw new IllegalStateException("Queue is empty");
      //otherwise return the front most element
      return q[0];
   }
}
     