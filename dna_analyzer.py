def is_valid_dna(sequence):
    sequence = sequence.upper()

    for base in sequence:
        if base not in "ATGC":
            return False

    return True


def count_bases(sequence):
    sequence = sequence.upper()

    return {
        "A": sequence.count("A"),
        "T": sequence.count("T"),
        "G": sequence.count("G"),
        "C": sequence.count("C")
    }


def gc_content(sequence):
    sequence = sequence.upper()

    g_count = sequence.count("G")
    c_count = sequence.count("C")

    total = len(sequence)

    if total == 0:
        return 0

    return ((g_count + c_count) / total) * 100


def dna_complement(sequence):
    sequence = sequence.upper()

    complement = ""

    for base in sequence:

        if base == "A":
            complement += "T"

        elif base == "T":
            complement += "A"

        elif base == "G":
            complement += "C"

        elif base == "C":
            complement += "G"

    return complement


def dna_to_rna(sequence):
    sequence = sequence.upper()

    return sequence.replace("T", "U")


dna = input("Enter a DNA sequence: ")


if is_valid_dna(dna):

    print("\nValid DNA sequence")

    print("Length:", len(dna))

    print("Base count:", count_bases(dna))

    print("GC content:",
          round(gc_content(dna), 2), "%")

    print("Complementary strand:",
          dna_complement(dna))

    print("RNA transcript:",
          dna_to_rna(dna))

else:
    print("Invalid DNA sequence")