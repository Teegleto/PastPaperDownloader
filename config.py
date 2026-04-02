"""
Configuration for exam boards, qualifications, and subjects.

Each subject has:
  - name: display name
  - spec_code: specification code
  - paper_codes: list of AQA filestore paper codes (AQA only)
  - url: official assessment resources page (fallback)
  - pmt_pages: Physics & Maths Tutor page URLs (alternative source)
"""

BOARDS = {
    "AQA": {
        "mathematics": {
            "name": "Mathematics",
            "spec_code": "8300",
            "paper_codes": [
                "83001F", "83001H", "83002F", "83002H", "83003F", "83003H",
            ],
            "url": "https://www.aqa.org.uk/subjects/mathematics/gcse/mathematics-8300/assessment-resources",
            "pmt_pages": [
                "https://www.physicsandmathstutor.com/past-papers/gcse-maths/aqa-paper-1/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-maths/aqa-paper-2/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-maths/aqa-paper-3/",
            ],
        },
        "english-language": {
            "name": "English Language",
            "spec_code": "8700",
            "paper_codes": ["87001", "87002"],
            "url": "https://www.aqa.org.uk/subjects/english/gcse/english-language-8700/assessment-resources",
        },
        "english-literature": {
            "name": "English Literature",
            "spec_code": "8702",
            "paper_codes": ["87021", "87022"],
            "url": "https://www.aqa.org.uk/subjects/english/gcse/english-literature-8702/assessment-resources",
        },
        "biology": {
            "name": "Biology",
            "spec_code": "8461",
            "paper_codes": ["84611F", "84611H", "84612F", "84612H"],
            "url": "https://www.aqa.org.uk/subjects/science/gcse/biology-8461/assessment-resources",
            "pmt_pages": [
                "https://www.physicsandmathstutor.com/past-papers/gcse-biology/aqa-paper-1/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-biology/aqa-paper-2/",
            ],
        },
        "chemistry": {
            "name": "Chemistry",
            "spec_code": "8462",
            "paper_codes": ["84621F", "84621H", "84622F", "84622H"],
            "url": "https://www.aqa.org.uk/subjects/science/gcse/chemistry-8462/assessment-resources",
            "pmt_pages": [
                "https://www.physicsandmathstutor.com/past-papers/gcse-chemistry/aqa-paper-1/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-chemistry/aqa-paper-2/",
            ],
        },
        "physics": {
            "name": "Physics",
            "spec_code": "8463",
            "paper_codes": ["84631F", "84631H", "84632F", "84632H"],
            "url": "https://www.aqa.org.uk/subjects/science/gcse/physics-8463/assessment-resources",
            "pmt_pages": [
                "https://www.physicsandmathstutor.com/past-papers/gcse-physics/aqa-paper-1/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-physics/aqa-paper-2/",
            ],
        },
        "combined-science-trilogy": {
            "name": "Combined Science: Trilogy",
            "spec_code": "8464",
            "paper_codes": [
                "8464B1F", "8464B1H", "8464B2F", "8464B2H",
                "8464C1F", "8464C1H", "8464C2F", "8464C2H",
                "8464P1F", "8464P1H", "8464P2F", "8464P2H",
            ],
            "url": "https://www.aqa.org.uk/subjects/science/gcse/combined-science-trilogy-8464/assessment-resources",
        },
        "geography": {
            "name": "Geography",
            "spec_code": "8035",
            "paper_codes": ["80351", "80352", "80353"],
            "url": "https://www.aqa.org.uk/subjects/geography/gcse/geography-8035/assessment-resources",
        },
        "history": {
            "name": "History",
            "spec_code": "8145",
            "paper_codes": ["81451", "81452"],
            "url": "https://www.aqa.org.uk/subjects/history/gcse/history-8145/assessment-resources",
        },
        "computer-science": {
            "name": "Computer Science",
            "spec_code": "8525",
            "paper_codes": ["85251", "85252"],
            "url": "https://www.aqa.org.uk/subjects/computer-science-and-it/gcse/computer-science-8525/assessment-resources",
        },
        "religious-studies-a": {
            "name": "Religious Studies A",
            "spec_code": "8062",
            "paper_codes": ["80621", "80622"],
            "url": "https://www.aqa.org.uk/subjects/religious-studies/gcse/religious-studies-a-8062/assessment-resources",
        },
        "french": {
            "name": "French",
            "spec_code": "8658",
            "paper_codes": ["8658LF", "8658LH", "8658RF", "8658RH",
                            "8658WF", "8658WH", "8658SF", "8658SH"],
            "url": "https://www.aqa.org.uk/subjects/languages/gcse/french-8658/assessment-resources",
        },
        "spanish": {
            "name": "Spanish",
            "spec_code": "8698",
            "paper_codes": ["8698LF", "8698LH", "8698RF", "8698RH",
                            "8698WF", "8698WH", "8698SF", "8698SH"],
            "url": "https://www.aqa.org.uk/subjects/languages/gcse/spanish-8698/assessment-resources",
        },
        "german": {
            "name": "German",
            "spec_code": "8668",
            "paper_codes": ["8668LF", "8668LH", "8668RF", "8668RH",
                            "8668WF", "8668WH", "8668SF", "8668SH"],
            "url": "https://www.aqa.org.uk/subjects/languages/gcse/german-8668/assessment-resources",
        },
    },
    "Edexcel": {
        "mathematics": {
            "name": "Mathematics",
            "spec_code": "1MA1",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/mathematics-2015.coursematerials.html",
            "pmt_pages": [
                "https://www.physicsandmathstutor.com/past-papers/gcse-maths/edexcel-paper-1/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-maths/edexcel-paper-2/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-maths/edexcel-paper-3/",
            ],
        },
        "english-language": {
            "name": "English Language",
            "spec_code": "1EN0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/english-language-2015.coursematerials.html",
        },
        "english-literature": {
            "name": "English Literature",
            "spec_code": "1ET0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/english-literature-2015.coursematerials.html",
        },
        "biology": {
            "name": "Biology",
            "spec_code": "1BI0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/biology-2016.coursematerials.html",
            "pmt_pages": [
                "https://www.physicsandmathstutor.com/past-papers/gcse-biology/edexcel-paper-1/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-biology/edexcel-paper-2/",
            ],
        },
        "chemistry": {
            "name": "Chemistry",
            "spec_code": "1CH0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/chemistry-2016.coursematerials.html",
            "pmt_pages": [
                "https://www.physicsandmathstutor.com/past-papers/gcse-chemistry/edexcel-paper-1/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-chemistry/edexcel-paper-2/",
            ],
        },
        "physics": {
            "name": "Physics",
            "spec_code": "1PH0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/physics-2016.coursematerials.html",
            "pmt_pages": [
                "https://www.physicsandmathstutor.com/past-papers/gcse-physics/edexcel-paper-1/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-physics/edexcel-paper-2/",
            ],
        },
        "combined-science": {
            "name": "Combined Science",
            "spec_code": "1SC0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/combined-science-2016.coursematerials.html",
        },
        "geography-a": {
            "name": "Geography A",
            "spec_code": "1GA0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/geography-a-2016.coursematerials.html",
        },
        "history": {
            "name": "History",
            "spec_code": "1HI0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/history-2016.coursematerials.html",
        },
        "computer-science": {
            "name": "Computer Science",
            "spec_code": "1CP2",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/computer-science-2020.coursematerials.html",
        },
        "french": {
            "name": "French",
            "spec_code": "1FR0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/french-2016.coursematerials.html",
        },
        "spanish": {
            "name": "Spanish",
            "spec_code": "1SP0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/spanish-2016.coursematerials.html",
        },
        "german": {
            "name": "German",
            "spec_code": "1GN0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/german-2016.coursematerials.html",
        },
    },
    "OCR": {
        "mathematics": {
            "name": "Mathematics",
            "spec_code": "J560",
            "url": "https://www.ocr.org.uk/qualifications/gcse/mathematics-j560-from-2015/assessment/",
            "pmt_pages": [
                "https://www.physicsandmathstutor.com/past-papers/gcse-maths/ocr-paper-1/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-maths/ocr-paper-2/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-maths/ocr-paper-3/",
            ],
        },
        "english-language": {
            "name": "English Language",
            "spec_code": "J351",
            "url": "https://www.ocr.org.uk/qualifications/gcse/english-language-j351-from-2015/assessment/",
        },
        "english-literature": {
            "name": "English Literature",
            "spec_code": "J352",
            "url": "https://www.ocr.org.uk/qualifications/gcse/english-literature-j352-from-2015/assessment/",
        },
        "biology-a-gateway-science": {
            "name": "Biology A (Gateway Science)",
            "spec_code": "J247",
            "url": "https://www.ocr.org.uk/qualifications/gcse/gateway-science-suite-biology-a-j247-from-2016/assessment/",
            "pmt_pages": [
                "https://www.physicsandmathstutor.com/past-papers/gcse-biology/ocr-gateway-paper-1/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-biology/ocr-gateway-paper-2/",
            ],
        },
        "chemistry-a-gateway-science": {
            "name": "Chemistry A (Gateway Science)",
            "spec_code": "J248",
            "url": "https://www.ocr.org.uk/qualifications/gcse/gateway-science-suite-chemistry-a-j248-from-2016/assessment/",
            "pmt_pages": [
                "https://www.physicsandmathstutor.com/past-papers/gcse-chemistry/ocr-gateway-paper-1/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-chemistry/ocr-gateway-paper-2/",
            ],
        },
        "physics-a-gateway-science": {
            "name": "Physics A (Gateway Science)",
            "spec_code": "J249",
            "url": "https://www.ocr.org.uk/qualifications/gcse/gateway-science-suite-physics-a-j249-from-2016/assessment/",
            "pmt_pages": [
                "https://www.physicsandmathstutor.com/past-papers/gcse-physics/ocr-gateway-paper-1/",
                "https://www.physicsandmathstutor.com/past-papers/gcse-physics/ocr-gateway-paper-2/",
            ],
        },
        "combined-science-a-gateway-science": {
            "name": "Combined Science A (Gateway)",
            "spec_code": "J250",
            "url": "https://www.ocr.org.uk/qualifications/gcse/gateway-science-suite-combined-science-a-j250-from-2016/assessment/",
        },
        "geography-b": {
            "name": "Geography B (Geography for Enquiring Minds)",
            "spec_code": "J384",
            "url": "https://www.ocr.org.uk/qualifications/gcse/geography-b-geography-for-enquiring-minds-j384-from-2016/assessment/",
        },
        "history-a": {
            "name": "History A (Explaining the Modern World)",
            "spec_code": "J410",
            "url": "https://www.ocr.org.uk/qualifications/gcse/history-a-explaining-the-modern-world-j410-from-2016/assessment/",
        },
        "computer-science": {
            "name": "Computer Science",
            "spec_code": "J277",
            "url": "https://www.ocr.org.uk/qualifications/gcse/computer-science-j277-from-2020/assessment/",
        },
    },
}
