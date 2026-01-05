import numpy as np
import scipy.stats as ss
################################################################

from qfm.core.types import MarketData, OptionSpec
from qfm.instruments.vanilla import Call, Put

###############################################################

def _d1_d2(md: MarketData, opt: OptionSpec, sigma: float):
    s, k, t = md.spot, opt.strike, opt.maturity # md : MarketData(spot, rate , dividend) 
    r, q = md.rate, md.dividend  # OptionSpec(strike,matirity) 

    d1 = (np.log(s / k) + (r - q + 0.5 * sigma**2) * t) / (sigma * np.sqrt(t))
    d2 = d1 - sigma * np.sqrt(t)
    return d1, d2


def price_bs(instrument,md: MarketData,opt: OptionSpec,sigma: float,) -> float:

    d1, d2 = _d1_d2(md, opt, sigma)
    s, k, t = md.spot, opt.strike, opt.maturity
    r, q = md.rate, md.dividend

    if isinstance(instrument, Call):
        return (s * np.exp(-q * t) * ss.norm.cdf(d1)- k * np.exp(-r * t) * ss.norm.cdf(d2))  # Black-Scholes formula for Call option
    if isinstance(instrument, Put): 
        return (k * np.exp(-r * t) * ss.norm.cdf(-d2)- s * np.exp(-q * t) * ss.norm.cdf(-d1))

    raise TypeError("Unsupported instrument type, it must be Call or Put.")
