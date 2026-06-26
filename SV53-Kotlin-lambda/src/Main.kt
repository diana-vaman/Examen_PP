import kotlin.random.Random
fun generateCollectionA(size:Int):Set<Int>
{
    val collections = mutableSetOf<Int>()
    var random=Random.Default
    while(collections.size < size)
    {
        var n=random.nextInt(1,1000)
        val numarator=8*n-18
        val numitor=2*n-9
        if(numitor!=0 && numitor>0)
        {
            val valoare=numarator/numitor
            collections.add(valoare)
        }
    }
    return collections
}
fun generateCollectionB(size: Int):Set<Int>
{
    val collections = mutableSetOf<Int>()
    var random=Random.Default
    while(collections.size < size)
    {
        var n=random.nextInt(1,1000)
        val numarator=9*n*n-48*n+16
        val numitor=3*n-8
        if(numarator!=0 && numitor>0) {
            val valoare = numarator / numitor
            collections.add(valoare)
        }
    }
    return collections
}
fun <A,B> produsCartezian(setA:Set<A>, setB:Set<B>):Set<Pair<A,B>>
{
    return setA.flatMap { a -> setB.map { b -> Pair(a,b) } }.toSet()
}
fun <T> intersectie(setA:Set<T>,setB:Set<T>):Set<T>
{
    return setA.intersect(setB)
}
fun main(args: Array<String>) {
    val size=3
    val collectionA = generateCollectionA(size)
    val collectionB = generateCollectionB(size)
    val prodCartezian = produsCartezian(collectionA,collectionB)
    val intersectie = intersectie(collectionA,collectionB)
    val rezultatul=hashSetOf<Any>().apply { addAll(prodCartezian); addAll(intersectie) }
    println(rezultatul)
}