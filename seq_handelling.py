filename = "sequence.fasta"
head = ""
seq = ""

file = open(filename, "r")
for line in file :
    line = line.strip()
    if line.startswith (">") :
        head = line
    else :
        seq = seq + line
file.close()

seq = seq.upper()

length = len(seq)
a_count = seq.count ("A")
t_count = seq.count ("T")
g_count = seq.count ("G")
c_count = seq.count ("C")

gc_count = (g_count + c_count)
gc_percent = (gc_count / length) * 100

print("Header :", head)
print("Length :", length)
print("A :",a_count)
print("T :",t_count)
print("G :",g_count)
print("C :",c_count)
print("GC content (%) :", gc_percent)