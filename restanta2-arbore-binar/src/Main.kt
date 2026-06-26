import java.io.File

class BinaryTreeNode(val value:String)
{
    var left:BinaryTreeNode? = null
    var right:BinaryTreeNode? = null
}
class BinaryTree
{
    var root:BinaryTreeNode? = null
    fun insert(word:String){
        root=insertRecursiv(root, word)
    }
    fun insertRecursiv(node:BinaryTreeNode?,word:String):BinaryTreeNode
    {
        if (node == null) {
            //crearea unui nod nou
            return BinaryTreeNode(word)
        }
        if(word<node.value){
            node.left=insertRecursiv(node.left,word)
        }
        else
        {
            node.right=insertRecursiv(node.right,word)
        }
        return node
    }
    //functor
    fun <R> map(functor: (String)->R):List<R>{
        var result = mutableListOf<R>()
        inOrder(root,functor,result)
        return result
    }
    //traversare in inordine
    private fun <R> inOrder(node: BinaryTreeNode?,functor:(String)->R, result: MutableList<R>){
        if(node!=null){
            inOrder(node.left,functor,result)
            result.add(functor(node.value))
            inOrder(node.right,functor,result)
        }
    }
}
fun readWordsFromFile(filename:String):List<String>{
    val input = File(filename)
    return input.readText(Charsets.UTF_8).split("\\s".toRegex())
}
fun main(args: Array<String>) {
    val tree = BinaryTree()
    val words = readWordsFromFile("test.txt")
    words.forEach{tree.insert(it)}
    val uppercaseWords=tree.map{it.uppercase()}
    println(uppercaseWords)
}
