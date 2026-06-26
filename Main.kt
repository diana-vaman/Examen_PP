package org.example
import java.util.*
class Bariera(private val nrMaxFire:Int){
    private val lock=java.lang.Object()
    private var waitingThreads=0
    fun await(){
        synchronized(lock){
            waitingThreads++
            if (waitingThreads<nrMaxFire){
                lock.wait()
            }
            else{
                lock.notifyAll()
            }
        }
    }
}
class MapThread(private val bariera:Bariera,
    private val map:HashMap<String,Int>,
    private val keyToProcess:List<String>):Thread(){
    var partialSum:Int=0
    override fun run(){
        println("Processing $name")
        for(key in keyToProcess){
            partialSum+=map[key]?:0
        }
        println("$name a terminat $partialSum")
        bariera.await()
    }
}
fun main(){
    val map=hashMapOf("a" to 1, "b" to 2, "c" to 3, "d" to 4)
    val bariera= Bariera(2)
    val t1= MapThread(bariera,map,listOf("a","b"))
    val t2= MapThread(bariera,map,listOf("c","d"))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    val total=t1.partialSum+t2.partialSum
    println(total)
}