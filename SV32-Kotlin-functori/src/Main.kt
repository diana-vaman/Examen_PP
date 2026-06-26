class HashMapFunctor<T,K>(val hashMap:HashMap<T,K>)
{
    fun map(function:(K)->(K)): HashMapFunctor<T,K>
    {
        var result = HashMap<T,K>()
        for((key,value) in hashMap)
        {
            result[key]=function(value)
        }
        return HashMapFunctor(result)
    }
}
fun main(args: Array<String>) {

    val mapa= hashMapOf<Int, Int>(Pair(1,1), Pair(2,2), Pair(3,3))
    println(HashMapFunctor(mapa).map { elem -> 3*elem -1 }.hashMap.toString())
}
