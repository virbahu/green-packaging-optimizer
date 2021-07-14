import numpy as np
MATERIALS={"cardboard":{"cost_per_kg":0.8,"co2_per_kg":0.5,"recyclable":0.9,"weight_factor":1.0},
           "recycled_plastic":{"cost_per_kg":1.5,"co2_per_kg":1.2,"recyclable":0.7,"weight_factor":0.6},
           "bioplastic":{"cost_per_kg":2.2,"co2_per_kg":0.3,"recyclable":0.5,"weight_factor":0.7},
           "molded_pulp":{"cost_per_kg":1.0,"co2_per_kg":0.2,"recyclable":0.95,"weight_factor":1.2},
           "reusable_crate":{"cost_per_kg":5.0,"co2_per_kg":3.0,"recyclable":1.0,"weight_factor":2.0}}
def evaluate(product_weight, trips_if_reusable=20, priorities=None):
    if priorities is None: priorities={"cost":0.3,"co2":0.4,"recyclability":0.3}
    results=[]
    for name,m in MATERIALS.items():
        pkg_weight=product_weight*0.15*m["weight_factor"]
        cost=pkg_weight*m["cost_per_kg"]/(trips_if_reusable if "reusable" in name else 1)
        co2=pkg_weight*m["co2_per_kg"]/(trips_if_reusable if "reusable" in name else 1)
        score=priorities["cost"]*(1-cost/5)+priorities["co2"]*(1-co2/2)+priorities["recyclability"]*m["recyclable"]
        results.append({"material":name,"cost":round(cost,2),"co2_kg":round(co2,3),"score":round(score,3)})
    return sorted(results,key=lambda x:-x["score"])
if __name__=="__main__":
    for r in evaluate(2.0): print(f"{r['material']}: score={r['score']}, cost=${r['cost']}, co2={r['co2_kg']}kg")
