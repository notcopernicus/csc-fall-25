public class queueDriver
{
   public static void main (String [] args)
   {
      //create a new queue object
      myQueue queue = new myQueue(3);
      
      //add str elements
      String [] names = {"Alice", "Cole", "Scott"};
      for (String s : names)
         queue.enqueue(s);
      
      //print queue
      queue.printQueue();
      
     
    
    
    
   }
}   
     