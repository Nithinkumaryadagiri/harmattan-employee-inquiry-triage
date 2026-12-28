"""Harmattan Employee Inquiry Triage. Synthetic learning project, no real employee data."""

ROUTES={"payroll":("Payroll",2),"contract":("HR Ops",3),"policy":("HR Ops",5),"access":("IT",1),"confidential":("HR Lead",1)}
KEYWORDS={"payroll":["pay","salary","bonus"],"contract":["contract","amendment","certificate"],
"policy":["policy","leave","holiday"],"access":["laptop","account","access"],"confidential":["confidential","complaint","harassment"]}
def classify(text):
    low=text.lower()
    for topic in ["confidential","payroll","contract","access","policy"]:
        if any(k in low for k in KEYWORDS[topic]): return topic
    return "policy"
def triage(text):
    topic=classify(text); owner,sla=ROUTES[topic]
    return {"topic":topic,"owner":owner,"sla_days":sla,"confidential":topic=="confidential"}

if __name__=="__main__":
    print(triage("Confidential question about my contract"))
    print(triage("Laptop access for a new joiner"))
