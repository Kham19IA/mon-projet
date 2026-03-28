import streamlit as st

# --- LOI DU CHEMINEMENT ---

def E(Ic):
    return Ic

def D(E_Ic, operateur):
    return E_Ic * operateur

def A(Ic, operateur):
    return D(E(Ic), operateur)

# --- INTERFACE ---

st.title("Loi du cheminement")

st.text("""
Le système repose sur un cadre scientifique opératoire.

L’utilisateur entre ses propres données.
Ces données constituent l’information complète (Ic).

Le cadre n’impose aucune valeur, aucun modèle, aucune hypothèse.

Il agit uniquement selon la loi :
A = D(E(Ic))

L’information complète génère une émergence.
Cette émergence est ensuite régulée par un opérateur (0 à 9),
dont la valeur numérique reste pure.

L’opérateur définit le cheminement appliqué à l’émergence.

Le cadre ne calcule pas à la place du réel,
il opère sur la structure du réel.

Quel que soit le domaine :
biologie, physique, chimie, économie, stratégie ou autre,

l’utilisateur injecte ses propres données,
et le cadre produit une amplitude exploitable.

Le système est universel,
car il ne dépend pas du contenu,
mais du processus.
""")

password = st.text_input("Code d'accès", type="password")

if password == "1234":

    Ic = st.number_input("Information complète (Ic)")
    operateur = st.slider("Opérateur (0 à 9)", 0, 9)

    if st.button("Calculer"):
        resultat = A(Ic, operateur)
        st.write("Amplitude (A) :", resultat)

else:
    st.write("Accès privé")