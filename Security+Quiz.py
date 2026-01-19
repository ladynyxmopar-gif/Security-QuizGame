questions = [
    {
        "topic": "General Security Concepts",
        "question": "Which principle ensures users are granted only the minimum access necessary to perform their job functions?",
        "choices": ["Defense in depth", "Least privilege", "Separation of duties", "Availability"],
        "answer": "B",
        "explanation": "Least privilege limits access rights to only what is required, reducing the risk of misuse or compromise."
    },
    {
        "topic": "General Security Concepts",
        "question": "Which element of the CIA triad is primarily concerned with preventing unauthorized data modification?",
        "choices": ["Confidentiality", "Availability", "Integrity", "Authentication"],
        "answer": "C",
        "explanation": "Integrity ensures data has not been altered or tampered with without authorization."
    },
    {
        "topic": "General Security Concepts",
        "question": "What is the main purpose of a security policy?",
        "choices": ["To enforce encryption algorithms", "To define acceptable and unacceptable behavior", "To configure network firewalls", "To detect intrusions"],
        "answer": "B",
        "explanation": "Security policies provide high-level rules and expectations for how systems and data should be protected."
    },
    {
        "topic": "General Security Concepts",
        "question": "Which term best describes the potential impact of a threat exploiting a vulnerability?",
        "choices": ["Likelihood", "Exposure", "Risk", "Control"],
        "answer": "C",
        "explanation": "Risk is the potential for loss or damage when a threat exploits a vulnerability."
    },
    {
        "topic": "General Security Concepts",
        "question": "Which concept combines multiple layers of security controls to protect assets?",
        "choices": ["Zero trust", "Least privilege", "Defense in depth", "Redundancy"],
        "answer": "C",
        "explanation": "Defense in depth uses multiple overlapping safeguards to reduce the chance of a single point of failure."
    },
    {
        "topic": "Threats and Vulnerabilities",
        "question": "Which type of malware encrypts a victim’s data and demands payment for its release?",
        "choices": ["Trojan", "Worm", "Ransomware", "Spyware"],
        "answer": "C",
        "explanation": "Ransomware encrypts files and requires payment to restore access."
    },
    {
        "topic": "Threats and Vulnerabilities",
        "question": "Which attack relies on manipulating people rather than exploiting technical vulnerabilities?",
        "choices": ["SQL injection", "Buffer overflow", "Social engineering", "Denial-of-service"],
        "answer": "C",
        "explanation": "Social engineering exploits human behavior instead of software flaws."
    },
    {
        "topic": "Threats and Vulnerabilities",
        "question": "A vulnerability that is unknown to the software vendor and has no available patch is known as a:",
        "choices": ["Logic bomb", "Backdoor", "Zero-day vulnerability", "Insider threat"],
        "answer": "C",
        "explanation": "Zero-day vulnerabilities are unknown to vendors and can be exploited before a fix exists."
    },
    {
        "topic": "Threats and Vulnerabilities",
        "question": "Which scenario BEST describes an insider threat?",
        "choices": ["An attacker launches malware from a foreign country", "An employee misuses legitimate access to steal data", "A hacker exploits an unpatched server", "A phishing email is sent to multiple users"],
        "answer": "B",
        "explanation": "Insider threats involve trusted users abusing authorized access."
    },
    {
        "topic": "Threats and Vulnerabilities",
        "question": "Which issue is MOST commonly caused by poor system configuration?",
        "choices": ["Zero-day exploits", "Social engineering attacks", "Open ports and unnecessary services", "Hash collisions"],
        "answer": "C",
        "explanation": "Misconfigurations often leave unused services or open ports exposed."
    },
    {
        "topic": "Security Architecture",
        "question": "What is the primary purpose of network segmentation?",
        "choices": ["Increase bandwidth", "Reduce network latency", "Limit the spread of attacks", "Improve encryption strength"],
        "answer": "C",
        "explanation": "Segmentation isolates systems to prevent attackers from moving laterally."
    },
    {
        "topic": "Security Architecture",
        "question": "Which network zone is commonly used to host public-facing services such as web servers?",
        "choices": ["Internal network", "Management network", "Demilitarized zone (DMZ)", "Private VLAN"],
        "answer": "C",
        "explanation": "A DMZ separates public services from the internal network for added security."
    },
    {
        "topic": "Security Architecture",
        "question": "What is the primary difference between an IDS and an IPS?",
        "choices": ["IDS blocks traffic; IPS only monitors", "IDS encrypts traffic; IPS decrypts traffic", "IDS detects threats; IPS can actively block them", "IDS is hardware-based; IPS is software-only"],
        "answer": "C",
        "explanation": "IDS detects malicious activity, while IPS can take action to stop it."
    },
    {
        "topic": "Security Architecture",
        "question": "Which control type is designed to stop an attack before it occurs?",
        "choices": ["Detective", "Corrective", "Preventive", "Compensating"],
        "answer": "C",
        "explanation": "Preventive controls are implemented to stop incidents from happening."
    },
    {
        "topic": "Security Architecture",
        "question": "Which security principle assumes no implicit trust and requires continuous verification?",
        "choices": ["Defense in depth", "Zero trust", "Least privilege", "Air gapping"],
        "answer": "B",
        "explanation": "Zero trust requires verification of every user, device, and request, regardless of location."
    }
]


def get_valid_answer():
    while True:
        ans = input("Your answer (A/B/C/D): ").strip().upper()
        if ans in ["A", "B", "C", "D"]:
            return ans
        print("Invalid input. Please enter A, B, C, or D.")


def run_quiz(question_list):
    score = 0
    missed = []

    for i, q in enumerate(question_list, start=1):
        print("\n----------------------------")
        print(f"Question {i} of {len(question_list)}")
        print(f"Topic: {q['topic']}")
        print(q["question"])

        print(f"A) {q['choices'][0]}")
        print(f"B) {q['choices'][1]}")
        print(f"C) {q['choices'][2]}")
        print(f"D) {q['choices'][3]}")

        user_answer = get_valid_answer()

        if user_answer == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect. Correct answer: {q['answer']}")
            print(f"Explanation: {q['explanation']}")
            missed.append(q)

    print("\n============================")
    print("Quiz Complete!")
    print(f"Score: {score} / {len(question_list)}")
    percent = (score / len(question_list)) * 100
    print(f"Percent: {percent:.1f}%")

    if missed:
        print("\n--- Review: Missed Questions ---")
        for q in missed:
            print("\nTopic:", q["topic"])
            print(q["question"])
            print("Correct answer:", q["answer"])
            print("Explanation:", q["explanation"])
    else:
        print("\nPerfect score!")


def main_menu():
    while True:
        print("\n=== Security+ Study Quiz ===")
        print("1) Start Quiz (All Questions)")
        print("2) Quit")

        choice = input("Choose an option (1-2): ").strip()

        if choice == "1":
            run_quiz(questions)
        elif choice == "2":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main_menu()
