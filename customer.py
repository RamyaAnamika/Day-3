class Customer:
    def __init__(self, name, purchase_history, account_age, avg_monthly_spending):
        self.name = name
        self.purchase_history = purchase_history  
        self.account_age = account_age 
        self.avg_monthly_spending = avg_monthly_spending  

    def predict_churn(self):
       
        total_purchases = len(self.purchase_history)
        
        
        if total_purchases < 3 and self.account_age < 6 and self.avg_monthly_spending < 500:
            churn_prob = 0.85   
            name="Its High leave"
        elif total_purchases > 10 or self.avg_monthly_spending > 2000:
            churn_prob = 0.1    
            name="Its Loyal leave"
        else:
            churn_prob = 0.4    
            name="Its Moderate leave"
        
        return churn_prob,name


# Example usage
cust1 = Customer("Ramya", ["item1", "item2"], 5, 52000)
cust2 = Customer("Bala", ["item1", "item2", "item3", "item4", "item5"], 12, 3500)

print(f"{cust1.name} churn probability: {cust1.predict_churn()}")
print(f"{cust2.name} churn probability: {cust2.predict_churn()}")
