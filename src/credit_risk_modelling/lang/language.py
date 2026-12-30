TEXTS = {
    "it": {
        "language_select": "Seleziona la lingua",
        "home_page": {
            "link": "Home",
            "title": "Il mio sito sul Credit Risk Modelling",
            "welcome": "Benvenuto! Qui esploreremo i concetti dal libro di David Jamieson Bolder.",
            "choose_topic": "Scegli un argomento dal menu laterale per approfondire.",
        },
        "getting_started": {
            "link": "Concetti base",
            "title": "Concetti base",
            "risks": """
Nel credit risk si è interessati a:

- **Rischio di default**: il mancato pagamento delle obbligazioni da parte della
  controparte (o debitore).
- **Rischio di deterioramento**: il peggioramento della capacità della controparte di
  rimborsare i propri debiti, che rende più probabile il default.
""",
            "applications": """
Ci sono due principali applicazioni dei modelli di credit risk:

- **Il pricing**
- **La valutazione del rischio di credito delle esposizioni**
""",
            "losses": """
Nel credit risk si osserva la distribuzione delle perdite. Chi fa pricing è interessato
alla parte centrale della distribuzione, mentre il risk manager è più interessato alla coda.
""",
            "distribution": "Distribuzione delle perdite",
            "portfolio": """
I grafici mostrano le perdite simulate di un portafoglio di esempio: 100 controparti, con
probabilità di default ed esposizioni diverse tra loro, default indipendenti e un'esposizione
totale di 1000. Le perdite non sono mai negative e il rischio sta nella coda destra:

- **Perdita attesa**: la perdita media.
- **VaR 95%**: la perdita che non viene superata nel 95% dei casi.
- **Expected shortfall 95%**: la perdita media nel peggiore 5% dei casi.
""",
            "loss": "Perdita",
            "expected_loss": "Perdita attesa",
            "pdf_title": "Densità delle perdite",
            "cdf_title": "Distribuzione cumulata delle perdite",
            "cdf_intro": "La stessa distribuzione, in forma cumulata:",
        },
    },
    "en": {
        "language_select": "Select Language",
        "home_page": {
            "link": "Home",
            "title": "My Credit Risk Modelling Website",
            "welcome": "Welcome! Here we will explore concepts from David Jamieson Bolder's book.",
            "choose_topic": "Choose a topic from the sidebar to delve deeper.",
        },
        "getting_started": {
            "link": "Basic concepts",
            "title": "Basic concepts",
            "risks": """
Credit risk is concerned with:

- **Default risk**: a counterparty (or obligor) failing to meet its obligations.
- **Migration risk**: the deterioration of an obligor's ability to pay, which makes
  default more probable.
""",
            "applications": """
There are two main applications of credit-risk models:

- **Pricing credit risk**
- **Measuring the riskiness of credit exposures**
""",
            "losses": """
The distribution of default losses is the object of central interest for credit-risk
modellers. Pricing focuses on the central part of the distribution, while risk management
is more interested in its tail.
""",
            "distribution": "Loss distribution",
            "portfolio": """
The charts show the simulated losses of a sample portfolio: 100 counterparties, each with its
own default probability and exposure, independent defaults and a total exposure of 1000.
Losses are never negative and the risk lies in the right tail:

- **Expected loss**: the average loss.
- **95% VaR**: the loss that is not exceeded in 95% of cases.
- **95% expected shortfall**: the average loss in the worst 5% of cases.
""",
            "loss": "Loss",
            "expected_loss": "Expected loss",
            "pdf_title": "Loss density",
            "cdf_title": "Cumulative loss distribution",
            "cdf_intro": "The same distribution, in cumulative form:",
        },
    },
}
