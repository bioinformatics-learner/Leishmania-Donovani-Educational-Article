# Beginner Bioinformatics & Lab QC Script for Leishmania Study Notes
# Connects wet-lab DNA purity checks (Part 2) with sequence metrics (Part 4)

def analyze_sequence(seq_id, dna_seq):
    clean_seq = dna_seq.strip().upper()
    length = len(clean_seq)
    gc_count = clean_seq.count("G") + clean_seq.count("C")
    gc_percent = (gc_count / length) * 100 if length > 0 else 0
    return {
        "Sequence ID": seq_id,
        "Length (bp)": length,
        "GC Content (%)": round(gc_percent, 2)
    }

def check_dna_purity(sample_name, a260, a280):
    ratio = round(a260 / a280, 2)
    status = "Good purity (~1.8)" if 1.75 <= ratio <= 1.95 else "Check for protein/RNA carryover"
    return f"{sample_name}: A260/A280 = {ratio} -> {status}"

if __name__ == "__main__":
    # Example sample sequence snippet & spectrophotometry reading
    sample_seq = "ATGCGTACGTTAGCTAGCTAGCATCGATCGTAGCTAGCTAGCATCG"
    seq_summary = analyze_sequence("L_donovani_kDNA_example", sample_seq)

    print("=== Sequence Summary ===")
    for key, value in seq_summary.items():
        print(f"{key}: {value}")

    print("\n=== Spectrophotometry Purity Check ===")
    print(check_dna_purity("Sample_01", a260=1.82, a280=1.00))
