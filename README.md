# TrustRoute 
## Problem statement
Delivery workers face unpredictable weekly risks (accidents, fraud, high-risk routes, weather issues). A fixed monthly insurance premium does not match their dynamic workload. Guidewire asks us to design a Weekly Premium Model + a platform that helps delivery workers stay informed about their risk and premiums.


### Personas and  Scenarios
- **Persona 1: Raju – Swiggy Delivery Partner**
   - Works 10–12 hours daily
   - High-risk zones at night
   -  Wants low, flexible premiums
   -  Scenario: Raju’s premium increases if he works more night shifts this week.
- **Persona 2: Kavya – Zomato Delivery Partner**
  - Prefers morning shifts
  - Usually low-risk
  - Scenario: Kavya gets a lower weekly premium because her risk score is low.
- **Persona 3: Suresh - Amazon Flex Worker**
  - Travels long distances
  - Roads vary in safety
  - Scenario: Premium adjusts when he delivers in remote or unsafe areas.


### Workflow
- worker collects into the platform
- System collects weekly data:
  - Hours worked
  - Zones covered
  - Weather & traffic risk
  - Past fraud score
- AI risk score is calculated
- Weekly premium is generated
- Worker sees:
   - Risk score
   - Reason for premium
   - Ways to reduce premium
- Worker pays & gets coverage instantly

### Weekly Premium Model
- **Formula:**
  - Weekly Premium = Base Rate + Risk Score + Fraud Score
- **Risk Score Parameters**
   - Night time deliveries
   - Accident prone routes
   - Weather
   - Distance travelled
- **Fraud Score Parameters**
   - Fake location patterns
   - Sudden abnormal route deviations
   - Suspicious GPS behaviour
- **Why Mobile platform?:**
   - Delivery workers always carry smartphones
   - Works during on road shifts
   - Instant notifications
    
### AI/ML Integration
- **Risk prediction model** → Predicts dangerous routes
- **Premium calculation model** → Calculates based on live + historical data
- **Fraud detection model** → Detects fake GPS, jump locations, abnormal behavior
- **Recommendation engine** → Suggests actions to reduce next week’s premium

### Tech Stack
- **Frontend:** Flutter (Mobile App)
- **Backend:** Node.js / Java Spring Boot
- **Database:** PostgreSQL
- **ML:** Python, Scikit-Learn
- **Version Control:** GitHub
