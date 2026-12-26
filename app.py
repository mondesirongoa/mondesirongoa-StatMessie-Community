"""StatMessie Community — interface de test du moteur 3.0."""
import inspect
import json
import math
import streamlit as st
import core, descriptive, probabilites, lois, va, est, graphiques, distributions
import tests_statistiques as tests
from tests_statistiques import shapiro_wilk as sw
from tests_statistiques import commun
import pedagogie

st.set_page_config(page_title="StatMessie Community", page_icon="📊", layout="wide")
st.title("📊 StatMessie Community")
st.caption("Prototype 3.1 · Moteur StatMessie 3.0 · Laboratoire de test")
modules = {"Calculs élémentaires": core, "Statistiques descriptives": descriptive,
           "Probabilités": probabilites, "Estimations": est,
           "Graphiques": graphiques, "Tests statistiques": tests,
           "Outils numériques": distributions}
menu=st.sidebar.selectbox("Navigation", ["Accueil", *modules, "Lois de probabilité", "Variables aléatoires", "Diagnostic"])
def parse(s):
    return json.loads(s)
def show(fiche):
    st.subheader("Résultat")
    r=fiche["resultat"]
    if isinstance(r,(int,float)) and not isinstance(r,bool): st.metric("Valeur", f"{r:.8g}")
    else: st.write(r)
    if fiche.get("formule"):
        st.subheader("Formule"); st.latex(fiche["formule"])
    st.write(fiche.get("explication",""))
    with st.expander("Étapes de calcul", expanded=True):
        for i,e in enumerate(fiche["etapes"],1):
            st.markdown(f"**{i}. {e['titre']}**")
            st.write({k:v for k,v in e.items() if k!='titre'})
    with st.expander("Diagnostic — fiche complète"):
        st.write(fiche)
defaults={"donnees":[10,12,14,16,18],"x":[10,12,14,16,18],"y":[11,13,15,17,19],
          "observe":[20,30,50],"attendu":[25,25,50],"tableau":[[20,30],[30,20]],
          "bornes":[0,10,20],"alpha":0.05,"confiance":0.95,"moyenne_H0":0,
          "variance_H0":1,"loi":"normale","r":2,"n":10,"k":3,"N":20,"K":8,
          "p":0.5,"p_a":0.4,"p_b":0.5,"p_intersection":0.2,"p_condition":0.5,
          "p_b_sachant_a":0.5,"favorables":3,"possibles":10,"corrigee":False,
          "x": [10,12,14,16,18],"t":1,"ddl":5,"d1":5,"d2":10,"a":0,"b":1,"mu":0,"sigma":1,"lambda_":2,
          "t":1,"f":2,"W":0.95,"x": [10,12,14,16,18]}
def run_form(fn, key, obj=None):
    sig=inspect.signature(fn)
    kwargs={}
    for name,param in sig.parameters.items():
        if name=="repartition":
            st.info("K-S : loi continue entièrement spécifiée, sans paramètres estimés sur l’échantillon.")
            law=lois.Normale(st.number_input("μ",value=0.0),st.number_input("σ",min_value=0.000001,value=1.0))
            kwargs[name]=law.repartition
            continue
        default=param.default if param.default is not inspect.Parameter.empty else defaults.get(name,0)
        if fn is est.maximum_vraisemblance and name=="donnees": default=[0,1,0,1,1]
        if name=="x" and (fn.__name__=="normal_repartition" or obj is not None): default=0
        if isinstance(default,bool):
            kwargs[name]=st.checkbox(name,value=default,key=key+name)
        else:
            if name=="loi" and fn.__name__=="maximum_vraisemblance":
                kwargs[name]=st.selectbox(name,["normale","bernoulli","poisson","exponentielle"],key=key+name)
            else:
                raw=st.text_input(name,value=json.dumps(default,ensure_ascii=False),key=key+name,
                                  help="Format JSON : listes [1,2,3], nombres 0.05, texte entre guillemets.")
                try: kwargs[name]=json.loads(raw)
                except ValueError:
                    st.error("Format JSON invalide : "+name); return
    if st.button("Calculer et expliquer",key=key+"go",type="primary"):
        try:
            fiche=pedagogie.expliquer(fn,**kwargs)
            show(fiche)
            if fn is graphiques.histogramme:
                st.bar_chart({"Effectifs": fiche["resultat"]})
            elif fn is graphiques.boite_moustaches:
                st.write("Résumé pour la boîte à moustaches", fiche["resultat"])
        except Exception as e:
            st.error(f"{type(e).__name__} : {e}")
if menu=="Accueil":
    st.header("Bienvenue dans le laboratoire")
    st.write("Choisis un module dans le menu latéral. Les calculs sont exécutés par la bibliothèque Python, sans bibliothèque statistique externe.")
    st.info("Prototype de validation : certaines explications sont générales et certaines méthodes sont approximatives. Vérifie les hypothèses avant d’interpréter les tests.")
    st.write("Saisie des séries : `[10, 12, 14, 16, 18]`. Les paramètres sont modifiables pour chaque opération.")
elif menu in modules:
    mod=modules[menu]
    if menu=="Tests statistiques":
        names=list(tests.__all__)
    else:
        names=[n for n,f in inspect.getmembers(mod,inspect.isfunction) if not n.startswith("_") and f.__module__==mod.__name__ and n!="valider_donnees"]
        if menu=="Estimations": names.append("MOY")
    name=st.selectbox("Opération",names)
    run_form(getattr(mod,name),menu+name)
elif menu=="Lois de probabilité":
    names=["Bernoulli","Binomiale","Poisson","Geometrique","Hypergeometrique","UniformeDiscrete","Uniforme","Exponentielle","Normale","KhiDeux","Student","Fisher"]
    name=st.selectbox("Loi",names); cls=getattr(lois,name)
    params={}
    for k in inspect.signature(cls).parameters:
        val=defaults.get(k,1)
        if k=="mu": val=0
        params[k]=st.text_input(k,json.dumps(val),key=name+k)
    try:
        obj=cls(**{k:json.loads(v) for k,v in params.items()})
        method=st.selectbox("Méthode",[m for m in ["probabilite","densite","repartition","esperance","variance","ecart_type"] if hasattr(obj,m)])
        run_form(getattr(obj,method),name+method,obj)
    except (ValueError,TypeError,OverflowError) as e: st.error(str(e))
elif menu=="Variables aléatoires":
    kind=st.selectbox("Type",["VA discrète","Loi conjointe"])
    raw=st.text_input("Distribution (JSON)",'[[0,0.3],[1,0.7]]' if kind=="VA discrète" else '[[0,0,0.5],[1,1,0.5]]')
    try:
        rows=json.loads(raw)
        obj=va.VA(dict(rows)) if kind=="VA discrète" else va.LC({(a,b):p for a,b,p in rows})
        names=[m for m in ["proba","rep","esp","var","ecart_type","moment","moment_centre","fonction_generatrice","marginales","covariance","correlation","combinaison"] if hasattr(obj,m)]
        m=st.selectbox("Méthode",names); run_form(getattr(obj,m),kind+m,obj)
    except (ValueError,TypeError,OverflowError) as e: st.error(str(e))
else:
    st.write("Modules chargés",list(modules))
    st.write("Version du moteur : 3.0 ; interface : 3.1")
    st.write("Notices pédagogiques enregistrées :",len(pedagogie.NOTICES))
    st.info("Les tests automatisés sont disponibles dans le dossier tests/ de l’archive.")
