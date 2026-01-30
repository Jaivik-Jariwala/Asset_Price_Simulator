import math
import numpy as np

class AssetModel:
    """
    Implement Normal and Log-Normal Distribution
    """
    def __init__(self,mu,sigma):
        self.mu = mu
        self.sigma = sigma
    
    def theoretical_expected_price(self):
        """
        Calculates E[X] for a Log-Normal variable.
        Formula: exp(mu + sigma^2 / 2)
        """
        term = self.mu + (0.5 * self.sigma**2)
        return math.exp(term)

    def theoretical_variance(self):
        """
        calculate variance V[X] as exp(2*mu +sigma^2) * (exp(sigma^2) - 1)
        """
        term1 = math.exp(2*self.mu +self.sigma**2)
        term2 = math.exp(self.sigma**2) - 1

        return term1 + term2
    
    def simulate_price_path(self,start_price,days):
        """
        Generate a random price path using Geometric Brownian Motion, 
        price follows Log-Normal Distribution
        P_t = P_0 * exp ((mu - 0.5*sigma^2)*t + sigma*W_t)
        """

        dt = 1/252
        Z = np.random.normal(0,1,days)
        drift = (self.mu - 0.5 *self.sigma**2) * dt
        diffusion = self.sigma * math.sqrt(dt) * Z

        daily_returns = np.exp(drift+diffusion)

        price_path = [start_price]
        for ret in daily_returns:
            price_path.append(price_path[-1] *ret)
        
        return price_path