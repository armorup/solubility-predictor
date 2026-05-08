import numpy as np
from rdkit import Chem
from rdkit.Chem import Descriptors

# Extract chemistry features from SMILES
def featurize(smiles):
    mol = Chem.MolFromSmiles(smiles)

    if mol is None:
        return None
    
    try:
        features = []
        features.append(Descriptors.MolWt(mol))  # Molecular weight
        features.append(Descriptors.NumHDonors(mol))  # Number of hydrogen bond donors
        features.append(Descriptors.NumHAcceptors(mol))  # Number of hydrogen bond acceptors
        features.append(Descriptors.MolLogP(mol)) # LogP
        features.append(Descriptors.MolLogP(mol))  # Hydrophobicity
        features.append(Descriptors.RingCount(mol))  # Number of rings
        features.append(Descriptors.NumRotatableBonds(mol))  # Number of rotatable bonds
        features.append(Descriptors.TPSA(mol))  # Topological polar surface area

        return np.array(features)
    except:
        return None

