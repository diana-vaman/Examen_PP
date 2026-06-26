interface Persoana{
    val nume:String
}
class Agenda(private val persoane:List<Persoana>){
    fun cautaPersoana(nume:String):Persoana?{
        return persoane.find{ persoana -> persoana.nume==nume }
    }
}
class PersoanaImp(override val nume:String):Persoana

fun main() {
    val utilizatori= listOf(
        PersoanaImp("Ana Maria"),
        PersoanaImp("Ana Mary"),
        PersoanaImp("Ana Fish"),
        PersoanaImp("Alex Fish")
    )
    val agenda=Agenda(utilizatori)
    val rezultat=agenda.cautaPersoana("Ana Maria")
    if(rezultat!=null)
        println(rezultat.nume)
    else
        println("Nu s a gasit persoana")
}