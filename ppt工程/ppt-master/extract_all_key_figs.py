# -*- coding: utf-8 -*-
import pymupdf
import os

pdf_path = r"C:\Users\alone\OneDrive\Desktop\materia\文献库\papers\buaa课题组\11脉冲放电法制备Fe基非晶合金及性能研究-刘车凯博士论文.pdf"
doc = pymupdf.open(pdf_path)

out_dir = r"c:\Users\alone\OneDrive\Desktop\tools\ppt工程\ppt-master\extracted_figures"

# Let's extract images from key pages
pages_to_check = {
    89: "fig52_apparatus", # page 90
    91: "fig54_methods_compare", # page 92
    98: "fig61_crater_compare", # page 99
    99: "fig63_volume_compare", # page 100
    101: "fig65_sem_psd", # page 102
    102: "fig67_dmax_energy", # page 103
    103: "fig68_powdermethods", # page 104
    105: "fig70_aes_mapping", # page 106
    106: "fig71_aes_depth", # page 107
    107: "fig73_resistivity_pressure", # page 108
    109: "fig76_cooling_kerosene", # page 110
    110: "fig79_cooling_compare", # page 111
    118: "fig87_core_morphology", # page 119
    120: "fig90_core_loss_temp", # page 121
    121: "fig91_permeability_temp", # page 122
    122: "fig92_core_size_sem", # page 123
    123: "fig93_loss_frequency_size", # page 124
    125: "fig95_permeability_freq", # page 126
    126: "fig96_dcbias_size", # page 127
    127: "fig97_morphology_atom_vs_spark", # page 128
    133: "fig104_hysteresis_fesi", # page 134
    135: "fig106_ms_fesi_ratio", # page 136
    137: "fig110_benchmark_compare" # page 138
}

for p, name in pages_to_check.items():
    page = doc[p]
    imgs = page.get_images()
    for idx, img in enumerate(imgs):
        xref = img[0]
        base = doc.extract_image(xref)
        fname = f"{name}_p{p+1}_x{xref}.{base['ext']}"
        with open(os.path.join(out_dir, fname), "wb") as f:
            f.write(base["image"])
        print(f"Saved {fname} ({base['width']}x{base['height']})")

print("Done extracting key figures!")
