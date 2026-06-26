import asyncio
import re
from functional import seq

# Aceasta este corutina care proceseaza o singura BUCATA de text (Task-ul individual)
async def process_chunk(chunk):
    # Cedeaza controlul pentru a permite asyncio sa ruleze si alte corutine
    await asyncio.sleep(0) 
    
    # 1. Elimina spatiile multiple cu o expresie regulata
    rezz1 = re.sub(" +", " ", chunk)
    
    # 2. Elimina salturile la linie noua folosind PyFunctional
    rezz2 = seq(list(rezz1)).filter(lambda char: char != "\n").make_string("")
    
    return rezz2

async def main():
    # 0. Citim textul din fisierul text creat anterior
    try:
        with open("input.txt", "r", encoding="utf-8") as f:
            continut = f.read()
    except FileNotFoundError:
        print("Eroare: Creeaza un fisier 'input.txt' in acest folder inainte sa rulezi!")
        return

    # 1. IMPACHETEAZA (Pack): Impartim textul in mai multe bucati de ex. 500 de caractere
    chunk_size = 500
    chunks = [continut[i:i + chunk_size] for i in range(0, len(continut), chunk_size)]

    # 2. PROCESEAZA (Process): Lansam o corutina pentru fiecare bucata in mod concurent
    print(f"Am impartit textul in {len(chunks)} bucati. Incepem procesarea...")
    tasks = [asyncio.ensure_future(process_chunk(chunk)) for chunk in chunks]
    
    # Asteptam ca toate bucatile sa fie procesate asincron
    processed_chunks = await asyncio.gather(*tasks)

    # 3. DESPACHETEAZA (Unpack): Reasamblam bucatile procesate intr-un singur text curat
    text_final = "".join(processed_chunks)

    # 4. Generam noul fisier la sfarsit
    with open("ebook_modificat.txt", "w", encoding="utf-8") as f:
        f.write(text_final)
        
    print("Procesarea a fost finalizata! Verifica 'ebook_modificat.txt'.")

if __name__ == '__main__':
    asyncio.run(main())