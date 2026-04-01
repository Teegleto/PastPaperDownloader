"""
Configuration for exam boards, qualifications, and subjects.
Each board maps to a dict of subject keys, each containing:
  - name: display name
  - spec_code: specification code
  - url: assessment resources page URL
"""

BOARDS = {
    "AQA": {
        "mathematics": {
            "name": "Mathematics",
            "spec_code": "8300",
            "url": "https://www.aqa.org.uk/subjects/mathematics/gcse/mathematics-8300/assessment-resources",
        },
        "english-language": {
            "name": "English Language",
            "spec_code": "8700",
            "url": "https://www.aqa.org.uk/subjects/english/gcse/english-language-8700/assessment-resources",
        },
        "english-literature": {
            "name": "English Literature",
            "spec_code": "8702",
            "url": "https://www.aqa.org.uk/subjects/english/gcse/english-literature-8702/assessment-resources",
        },
        "biology": {
            "name": "Biology",
            "spec_code": "8461",
            "url": "https://www.aqa.org.uk/subjects/science/gcse/biology-8461/assessment-resources",
        },
        "chemistry": {
            "name": "Chemistry",
            "spec_code": "8462",
            "url": "https://www.aqa.org.uk/subjects/science/gcse/chemistry-8462/assessment-resources",
        },
        "physics": {
            "name": "Physics",
            "spec_code": "8463",
            "url": "https://www.aqa.org.uk/subjects/science/gcse/physics-8463/assessment-resources",
        },
        "combined-science-trilogy": {
            "name": "Combined Science: Trilogy",
            "spec_code": "8464",
            "url": "https://www.aqa.org.uk/subjects/science/gcse/combined-science-trilogy-8464/assessment-resources",
        },
        "geography": {
            "name": "Geography",
            "spec_code": "8035",
            "url": "https://www.aqa.org.uk/subjects/geography/gcse/geography-8035/assessment-resources",
        },
        "history": {
            "name": "History",
            "spec_code": "7042",
            "url": "https://www.aqa.org.uk/subjects/history/gcse/history-8145/assessment-resources",
        },
        "computer-science": {
            "name": "Computer Science",
            "spec_code": "8525",
            "url": "https://www.aqa.org.uk/subjects/computer-science-and-it/gcse/computer-science-8525/assessment-resources",
        },
        "religious-studies-a": {
            "name": "Religious Studies A",
            "spec_code": "8062",
            "url": "https://www.aqa.org.uk/subjects/religious-studies/gcse/religious-studies-a-8062/assessment-resources",
        },
        "french": {
            "name": "French",
            "spec_code": "8658",
            "url": "https://www.aqa.org.uk/subjects/languages/gcse/french-8658/assessment-resources",
        },
        "spanish": {
            "name": "Spanish",
            "spec_code": "8698",
            "url": "https://www.aqa.org.uk/subjects/languages/gcse/spanish-8698/assessment-resources",
        },
        "german": {
            "name": "German",
            "spec_code": "8668",
            "url": "https://www.aqa.org.uk/subjects/languages/gcse/german-8668/assessment-resources",
        },
    },
    "Edexcel": {
        "mathematics": {
            "name": "Mathematics",
            "spec_code": "1MA1",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/mathematics-2015.coursematerials.html#filterQuery=category:Pearson-UK:Category%2FExam-materials",
        },
        "english-language": {
            "name": "English Language",
            "spec_code": "1EN0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/english-language-2015.coursematerials.html#filterQuery=category:Pearson-UK:Category%2FExam-materials",
        },
        "english-literature": {
            "name": "English Literature",
            "spec_code": "1ET0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/english-literature-2015.coursematerials.html#filterQuery=category:Pearson-UK:Category%2FExam-materials",
        },
        "biology": {
            "name": "Biology",
            "spec_code": "1BI0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/biology-2016.coursematerials.html#filterQuery=category:Pearson-UK:Category%2FExam-materials",
        },
        "chemistry": {
            "name": "Chemistry",
            "spec_code": "1CH0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/chemistry-2016.coursematerials.html#filterQuery=category:Pearson-UK:Category%2FExam-materials",
        },
        "physics": {
            "name": "Physics",
            "spec_code": "1PH0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/physics-2016.coursematerials.html#filterQuery=category:Pearson-UK:Category%2FExam-materials",
        },
        "combined-science": {
            "name": "Combined Science",
            "spec_code": "1SC0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/combined-science-2016.coursematerials.html#filterQuery=category:Pearson-UK:Category%2FExam-materials",
        },
        "geography-a": {
            "name": "Geography A",
            "spec_code": "1GA0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/geography-a-2016.coursematerials.html#filterQuery=category:Pearson-UK:Category%2FExam-materials",
        },
        "history": {
            "name": "History",
            "spec_code": "1HI0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/history-2016.coursematerials.html#filterQuery=category:Pearson-UK:Category%2FExam-materials",
        },
        "computer-science": {
            "name": "Computer Science",
            "spec_code": "1CP2",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/computer-science-2020.coursematerials.html#filterQuery=category:Pearson-UK:Category%2FExam-materials",
        },
        "french": {
            "name": "French",
            "spec_code": "1FR0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/french-2016.coursematerials.html#filterQuery=category:Pearson-UK:Category%2FExam-materials",
        },
        "spanish": {
            "name": "Spanish",
            "spec_code": "1SP0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/spanish-2016.coursematerials.html#filterQuery=category:Pearson-UK:Category%2FExam-materials",
        },
        "german": {
            "name": "German",
            "spec_code": "1GN0",
            "url": "https://qualifications.pearson.com/en/qualifications/edexcel-gcses/german-2016.coursematerials.html#filterQuery=category:Pearson-UK:Category%2FExam-materials",
        },
    },
    "OCR": {
        "mathematics": {
            "name": "Mathematics",
            "spec_code": "J560",
            "url": "https://www.ocr.org.uk/qualifications/gcse/mathematics-j560-from-2015/assessment/",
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
        },
        "chemistry-a-gateway-science": {
            "name": "Chemistry A (Gateway Science)",
            "spec_code": "J248",
            "url": "https://www.ocr.org.uk/qualifications/gcse/gateway-science-suite-chemistry-a-j248-from-2016/assessment/",
        },
        "physics-a-gateway-science": {
            "name": "Physics A (Gateway Science)",
            "spec_code": "J249",
            "url": "https://www.ocr.org.uk/qualifications/gcse/gateway-science-suite-physics-a-j249-from-2016/assessment/",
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
