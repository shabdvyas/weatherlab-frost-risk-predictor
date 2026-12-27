"""Frost risk predictor - radiative cooling model."""
import math
def overnight_min(evening_temp_c, hours=10, cloud_percent=0, wind_kmh=5, dew_point_c=None):
    # cooling rate decays exponentially toward equilibrium; cloud/wind reduce cooling
    cloud_factor=1-0.75*(cloud_percent/100)
    wind_factor=1/(1+wind_kmh/12)
    max_drop=14*cloud_factor*wind_factor
    drop=max_drop*(1-math.exp(-hours/5))
    t_min=evening_temp_c-drop
    if dew_point_c is not None:
        # latent heat slows cooling near dew point
        t_min=max(t_min, dew_point_c-2.5)
    return round(t_min,1)

def frost_risk(t_min_c, dew_point_c):
    if t_min_c>2: return "No frost"
    if t_min_c>0: return "Ground frost possible in hollows"
    if dew_point_c<=-2 and t_min_c<=-2: return "Hard frost - crop damage likely"
    if t_min_c<=-2: return "Moderate frost"
    return "Light frost"

def advice(risk):
    return {"No frost":"No action needed.",
            "Ground frost possible in hollows":"Cover tender seedlings in low areas.",
            "Light frost":"Use fleece/covers for sensitive crops.",
            "Moderate frost":"Irrigate soil before evening, cover crops.",
            "Hard frost - crop damage likely":"Heaters/wind machines, harvest sensitive produce."}[risk]

if __name__=="__main__":
    scenarios=[(8,0,3,2),(10,80,20,5),(6,10,2,-1),(12,20,8,4),(5,0,1,-3)]
    for t,cloud,wind,dp in scenarios:
        tmin=overnight_min(t,cloud_percent=cloud,wind_kmh=wind,dew_point_c=dp)
        r=frost_risk(tmin,dp)
        print(f"Evening {t}C cloud={cloud}% wind={wind}km/h DP={dp}C -> Min {tmin}C | {r} | {advice(r)}")
