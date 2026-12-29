# Security engineer roadmap

390 study days, 5 a week, 60 to 90 minutes each. Days are numbered, not dated: if you miss one, just continue.

**Legal rule:** practise only on these labs, your own systems, or systems you have written permission to test.

## Contents

1. **Beginner:** Phase 1: Foundations, Phase 2: Web security
2. **Intermediate:** Phase 3: Systems and cryptography, Phase 4: Infrastructure and identity, OSCP: Finding weak points, OSCP: One machine
3. **Advanced:** OSCP: A whole network, Phase 5: Detection and response, Phase 6: Cloud, containers and pipelines, Phase 7: Advanced practice
4. **Expert:** Phase 8: Capstone, OSCP: Exam preparation

Then: interview prep and the expert track.

OSCP topics are extra to the 390 days, so take as long as you need. Most of their lessons are Hack The Box Academy modules, which need the paid [student plan](https://help.hackthebox.com/en/articles/7973133-getting-the-student-subscription). Subscribe after phase 4, when you reach the first OSCP topic. The exam itself is also paid.

## Level 1: Beginner

Learn how computers, networks and websites work, and how websites break.

### Phase 1: Foundations

Linux, networking and Python, from zero.

**You finish with:** A log analyzer and a small network inventory tool, both tested and on GitHub.

**Optional weekend challenge:** [Play two levels of OverTheWire Krypton](https://overthewire.org/wargames/krypton/)

#### Week 1: Linux: first steps

- [ ] **Day 1: Set up your workspace** (Learn)
  - Do: Make free accounts on pwn.college and GitHub. Create a private repo called security-notes with one Markdown file per week.
  - Done when: The first pwn.college challenge is solved and your notes repo exists.
  - Links: [pwn.college: hello](https://pwn.college/linux-luminarium/hello/), [GitHub](https://github.com/)
- [ ] **Day 2: Commands and arguments** (Learn)
  - Do: Work through the commands module in the browser terminal.
  - Done when: You can list, read, copy, move and delete files without looking anything up.
  - Links: [pwn.college: commands](https://pwn.college/linux-luminarium/commands/), [pwn.college: paths](https://pwn.college/linux-luminarium/paths/)
- [ ] **Day 3: Manuals and finding help** (Learn)
  - Do: Learn man, --help and searching inside a manual page.
  - Done when: You answered three questions about ls using only its manual.
  - Links: [pwn.college: man](https://pwn.college/linux-luminarium/man/)
- [ ] **Day 4: File globbing** (Learn)
  - Do: Practise matching many files with one pattern.
  - Done when: The module is finished and you noted what *, ? and [] match.
  - Links: [pwn.college: globbing](https://pwn.college/linux-luminarium/globbing/)
- [ ] **Day 5: Week review** (Make)
  - Do: Play Bandit levels 0 to 3, then write a one-page command cheat sheet in your own words.
  - Done when: Bandit level 3 is reached and the cheat sheet is committed.
  - Links: [Bandit level 0](https://overthewire.org/wargames/bandit/bandit0.html), [Bandit level 1](https://overthewire.org/wargames/bandit/bandit1.html), [Bandit level 2](https://overthewire.org/wargames/bandit/bandit2.html), [Bandit level 3](https://overthewire.org/wargames/bandit/bandit3.html)
- **Week 1 quiz**
  1. What is the difference between an absolute and a relative path? *Answer: An absolute path starts at / and works from anywhere. A relative path starts from your current folder.*
  2. What does the pattern *.txt match? *Answer: Every name in the current folder that ends in .txt, except hidden files.*
  - Say aloud, as in an interview: How do you learn a tool you have never used before?

#### Week 2: Linux: data and permissions

- [ ] **Day 6: Pipes and redirection** (Learn)
  - Do: Connect commands together and save their output.
  - Done when: You can explain stdin, stdout and stderr.
  - Links: [pwn.college: piping](https://pwn.college/linux-luminarium/piping/)
- [ ] **Day 7: Variables and the shell** (Learn)
  - Do: Learn shell variables, quoting and command substitution.
  - Done when: You wrote a two-line script that greets the current user.
  - Links: [pwn.college: variables](https://pwn.college/linux-luminarium/variables/), [pwn.college: data](https://pwn.college/linux-luminarium/data/)
- [ ] **Day 8: Processes** (Learn)
  - Do: List, pause, resume and stop processes.
  - Done when: You can find a process by name and explain what a PID is.
  - Links: [pwn.college: processes](https://pwn.college/linux-luminarium/processes/)
- [ ] **Day 9: Permissions** (Learn)
  - Do: Read and change file permissions, including setuid.
  - Done when: You can translate rwxr-x--- to numbers and explain why setuid is risky.
  - Links: [pwn.college: permissions](https://pwn.college/linux-luminarium/permissions/)
- [ ] **Day 10: Week review** (Make)
  - Do: Play Bandit levels 4 to 8. For each, write which command solved it and why.
  - Done when: Bandit level 8 is reached.
  - Links: [Bandit level 4](https://overthewire.org/wargames/bandit/bandit4.html), [Bandit level 5](https://overthewire.org/wargames/bandit/bandit5.html), [Bandit level 6](https://overthewire.org/wargames/bandit/bandit6.html), [Bandit level 7](https://overthewire.org/wargames/bandit/bandit7.html), [Bandit level 8](https://overthewire.org/wargames/bandit/bandit8.html)
- **Week 2 quiz**
  1. What does permission 640 allow? *Answer: The owner reads and writes, the group reads, everyone else gets nothing.*
  2. What is the difference between > and >>? *Answer: > replaces the file, >> adds to the end.*
  - Say aloud, as in an interview: Why is a setuid program a security risk?

#### Week 3: Linux: users, scripts and SSH

- [ ] **Day 11: Users and sudo** (Learn)
  - Do: Learn how accounts, groups and sudo fit together.
  - Done when: You can explain what /etc/passwd and /etc/shadow store.
  - Links: [pwn.college: users](https://pwn.college/linux-luminarium/users/)
- [ ] **Day 12: Chaining and scripts** (Learn)
  - Do: Combine commands with &&, || and small scripts.
  - Done when: You wrote a script that backs up a folder with today's date.
  - Links: [pwn.college: chaining](https://pwn.college/linux-luminarium/chaining/)
- [ ] **Day 13: Shell tools** (Learn)
  - Do: Do the shell and scripting lectures from the MIT Missing Semester.
  - Done when: You did at least two of the exercises.
  - Links: [MIT Missing Semester](https://missing.csail.mit.edu/2026/course-shell/)
- [ ] **Day 14: Encodings and archives** (Learn)
  - Do: Play Bandit levels 9 to 12, which cover text filters, base64 and compression.
  - Done when: Bandit level 12 is reached.
  - Links: [Bandit level 9](https://overthewire.org/wargames/bandit/bandit9.html), [Bandit level 10](https://overthewire.org/wargames/bandit/bandit10.html), [Bandit level 11](https://overthewire.org/wargames/bandit/bandit11.html), [Bandit level 12](https://overthewire.org/wargames/bandit/bandit12.html), [CyberChef](https://gchq.github.io/CyberChef/)
- [ ] **Day 15: Week review: SSH keys** (Make)
  - Do: Play Bandit levels 13 to 16, then create an SSH key and use it for GitHub.
  - Done when: You pushed to GitHub over SSH.
  - Links: [Bandit level 13](https://overthewire.org/wargames/bandit/bandit13.html), [Bandit level 14](https://overthewire.org/wargames/bandit/bandit14.html), [Bandit level 15](https://overthewire.org/wargames/bandit/bandit15.html), [Bandit level 16](https://overthewire.org/wargames/bandit/bandit16.html)
- **Week 3 quiz**
  1. Why is an SSH key safer than a password? *Answer: The private key never leaves your machine and cannot realistically be guessed.*
  2. Is base64 encryption? *Answer: No. It is encoding, and anyone can reverse it.*
  - Say aloud, as in an interview: How would you give a new colleague safe access to a server?

#### Week 4: Networking: how data moves

- [ ] **Day 16: A packet's journey** (Learn)
  - Do: Read the first half of the Packet Traveling series.
  - Done when: You can explain the difference between a MAC and an IP address.
  - Links: [Packet Traveling](https://www.practicalnetworking.net/series/packet-traveling/packet-traveling/)
- [ ] **Day 17: Switches, routers and ARP** (Learn)
  - Do: Finish the Packet Traveling series and draw a packet going from your Mac to a website.
  - Done when: Your drawing shows ARP, the default gateway and the router.
  - Links: [Packet Traveling](https://www.practicalnetworking.net/series/packet-traveling/packet-traveling/)
- [ ] **Day 18: Subnetting** (Learn)
  - Do: Start Subnetting Mastery and solve ten practice problems.
  - Done when: You can work out the network and broadcast address of a /26.
  - Links: [Subnetting Mastery](https://www.practicalnetworking.net/stand-alone/subnetting-mastery/)
- [ ] **Day 19: DNS by experiment** (Learn)
  - Do: Read the DNS comic, then create and break records in Mess With DNS.
  - Done when: You can explain A, CNAME, MX and TXT records.
  - Links: [How DNS works](https://dnsimple.com/comics/how-dns-works/), [Mess With DNS](https://messwithdns.net/)
- [ ] **Day 20: Week review: read real packets** (Make)
  - Do: Install Wireshark and capture yourself loading one website. Find the DNS lookup and the TCP handshake.
  - Done when: You have an annotated screenshot of SYN, SYN-ACK and ACK.
  - Links: [Wireshark guide](https://www.wireshark.org/docs/wsug_html_chunked/)
- **Week 4 quiz**
  1. Which protocol finds the MAC address for a local IP address? *Answer: ARP.*
  2. What are the three steps of a TCP handshake? *Answer: SYN, SYN-ACK, ACK.*
  - Say aloud, as in an interview: Explain how a packet gets from your laptop to a website.

#### Week 5: Networking: HTTP, TLS and scanning

- [ ] **Day 21: HTTP** (Learn)
  - Do: Read MDN's overview, then watch your own browser's Network tab.
  - Done when: You can explain methods, status codes, headers and cookies.
  - Links: [MDN: HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)
- [ ] **Day 22: HTTPS** (Learn)
  - Do: Read the HTTPS comic, then follow a TLS 1.3 connection byte by byte.
  - Done when: You can say what a certificate proves and what it does not.
  - Links: [How HTTPS works](https://dnsimple.com/comics/how-https-works/), [TLS 1.3 illustrated](https://tls13.xargs.org/)
- [ ] **Day 23: Sockets in Python** (Learn)
  - Do: Follow the socket guide and write a tiny echo server and client.
  - Done when: Your client gets its own message back.
  - Links: [Python socket guide](https://docs.python.org/3/howto/sockets.html)
- [ ] **Day 24: Seeing what is exposed** (Attack lab)
  - Do: Run a web server container on your own Mac and scan only localhost with Nmap.
  - Done when: You can explain open, closed and filtered ports.
  - Links: [Nmap manual](https://nmap.org/book/man.html), [Docker: learn](https://docs.docker.com/learn/)
- [ ] **Day 25: Week review: map your own machine** (Defend)
  - Do: List every listening port on your Mac. Decide which are needed and turn off one that is not.
  - Done when: You have a before and after list with a reason for each port.
  - Links: [Nmap manual](https://nmap.org/book/man.html)
- **Week 5 quiz**
  1. What does a TLS certificate prove? *Answer: That a trusted authority linked this public key to this domain name. It does not prove the site is honest.*
  2. What is the difference between a closed and a filtered port? *Answer: A closed port replies that nothing is listening. A filtered port gives no clear answer, usually because of a firewall.*
  - Say aloud, as in an interview: What happens when you type a URL and press Enter?

#### Week 6: Python: solid basics

- [ ] **Day 26: Exceptions and functions** (Learn)
  - Do: Do CS50P weeks 0 and 3 quickly, focusing on exceptions.
  - Done when: One problem from each week is solved.
  - Links: [CS50P week 0](https://cs50.harvard.edu/python/weeks/0/), [CS50P week 3](https://cs50.harvard.edu/python/weeks/3/)
- [ ] **Day 27: Libraries and APIs** (Learn)
  - Do: Do CS50P week 4 and call one public JSON API.
  - Done when: Your script prints one value from the API.
  - Links: [CS50P week 4](https://cs50.harvard.edu/python/weeks/4/), [Requests quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/)
- [ ] **Day 28: Testing** (Learn)
  - Do: Do CS50P week 5 and write three pytest tests.
  - Done when: All three tests pass, and one fails when you break the code.
  - Links: [CS50P week 5](https://cs50.harvard.edu/python/weeks/5/), [pytest](https://docs.pytest.org/en/stable/getting-started.html)
- [ ] **Day 29: Files and regular expressions** (Learn)
  - Do: Do CS50P weeks 6 and 7.
  - Done when: You can extract every IP address from a text file.
  - Links: [CS50P week 6](https://cs50.harvard.edu/python/weeks/6/), [CS50P week 7](https://cs50.harvard.edu/python/weeks/7/)
- [ ] **Day 30: Week review: classes** (Make)
  - Do: Do CS50P week 8, then rewrite an old LeetCode solution cleanly with type hints and tests.
  - Done when: The rewrite is committed with tests.
  - Links: [CS50P week 8](https://cs50.harvard.edu/python/weeks/8/)
- **Week 6 quiz**
  1. Why catch a specific exception and not every exception? *Answer: Catching everything hides real bugs.*
  2. What makes a test useful? *Answer: It fails when the code is wrong.*
  - Say aloud, as in an interview: Tell me about a piece of Python you are proud of.

#### Week 7: Project 1: log analyzer

- [ ] **Day 31: Plan and parse** (Make)
  - Do: Write a parser that turns web server log lines into Python objects.
  - Done when: It parses a 20-line sample with no errors.
  - Links: [argparse](https://docs.python.org/3/library/argparse.html)
- [ ] **Day 32: Count and summarise** (Make)
  - Do: Report top IPs, top paths and error rates.
  - Done when: One command prints a readable summary.
  - Links: [argparse](https://docs.python.org/3/library/argparse.html)
- [ ] **Day 33: Spot suspicious activity** (Defend)
  - Do: Flag many failed logins from one IP and requests for many missing pages.
  - Done when: It flags your planted bad lines and ignores normal ones.
  - Links: [OWASP: Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [ ] **Day 34: Test it properly** (Make)
  - Do: Add tests for broken lines, empty files and huge files.
  - Done when: Tests pass and cover bad input.
  - Links: [pytest](https://docs.pytest.org/en/stable/getting-started.html)
- [ ] **Day 35: Publish it** (Make)
  - Do: Write a README with a sample run, the detection logic and its limits.
  - Done when: A stranger could run it from the README.
  - Links: [Git practice](https://learngitbranching.js.org/)
- **Week 7 quiz**
  1. Why should a parser survive broken lines? *Answer: Real logs are messy, and attackers can send strange input on purpose.*
  2. What pattern suggests password guessing? *Answer: Many failed logins from one source, or for one account, in a short time.*
  - Say aloud, as in an interview: How would you find a brute-force attack in a log file?

#### Week 8: Project 2: network inventory tool

- [ ] **Day 36: Check one port** (Make)
  - Do: Write a function that checks whether a TCP port on localhost is open, with a timeout.
  - Done when: It is right for one open and one closed port.
  - Links: [Python socket guide](https://docs.python.org/3/howto/sockets.html)
- [ ] **Day 37: Make it fast** (Make)
  - Do: Use asyncio to check many ports, with a limit on simultaneous connections.
  - Done when: 1,000 localhost ports finish quickly and correctly.
  - Links: [asyncio streams](https://docs.python.org/3/library/asyncio-stream.html)
- [ ] **Day 38: Add guard rails** (Make)
  - Do: Make the tool refuse any address outside an allow-list file.
  - Done when: Scanning an unlisted address stops with a clear message.
  - Links: [argparse](https://docs.python.org/3/library/argparse.html)
- [ ] **Day 39: Turn it into a defence tool** (Defend)
  - Do: Save a baseline and report anything newly open since last time.
  - Done when: It alerts when you start a new container.
  - Links: [Docker: learn](https://docs.docker.com/learn/)
- [ ] **Day 40: Publish it** (Make)
  - Do: Add tests, a README and a clear legal-use section.
  - Done when: The repo is public and tidy.
  - Links: [pytest](https://docs.pytest.org/en/stable/getting-started.html)
- **Week 8 quiz**
  1. Why limit simultaneous connections? *Answer: Too many can overload the target or your own machine and give wrong results.*
  2. What is a security baseline? *Answer: A record of the normal, approved state that you compare against later.*
  - Say aloud, as in an interview: How would you notice a new service that nobody approved?

#### Week 9: How security people think

- [ ] **Day 41: Risk, threat and vulnerability** (Learn)
  - Do: Read the NIST Cybersecurity Framework overview and note its six functions.
  - Done when: You can define risk with an example from your own project.
  - Links: [NIST CSF](https://www.nist.gov/cyberframework)
- [ ] **Day 42: How vulnerabilities are scored** (Learn)
  - Do: Read the CVSS 4.0 base metrics and the EPSS introduction.
  - Done when: You can explain why a high CVSS score is not always urgent.
  - Links: [CVSS 4.0](https://www.first.org/cvss/v4.0/specification-document), [EPSS](https://www.first.org/epss/)
- [ ] **Day 43: What gets exploited** (Learn)
  - Do: Browse the CISA list and research three entries that affect software you know.
  - Done when: You wrote two sentences on each.
  - Links: [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [ ] **Day 44: A shared language for attacks** (Learn)
  - Do: Explore ATT&CK tactics, and its getting-started resources.
  - Done when: You can explain tactic, technique and procedure.
  - Links: [ATT&CK](https://attack.mitre.org/), [Resources](https://attack.mitre.org/resources/)
- [ ] **Day 45: Week review: protect yourself** (Defend)
  - Do: Turn on multi-factor login everywhere, use a password manager, and check your backups.
  - Done when: All your important accounts use MFA.
  - Links: [OWASP: Multifactor Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
- **Week 9 quiz**
  1. What is the difference between a vulnerability and a risk? *Answer: A vulnerability is a weakness. Risk is how likely it is to be used and how much it would hurt.*
  2. What does EPSS estimate? *Answer: The chance that a vulnerability will be exploited in the next 30 days.*
  - Say aloud, as in an interview: You have 500 vulnerabilities and one week. What do you fix first?

#### Week 10: Catch-up and checkpoint

- [ ] **Day 46: Catch-up day** (Learn)
  - Do: Finish anything you skipped. If nothing, play Bandit levels 17 to 20.
  - Done when: Nothing is left open from weeks 1 to 9.
  - Links: [Bandit level 17](https://overthewire.org/wargames/bandit/bandit17.html), [Bandit level 18](https://overthewire.org/wargames/bandit/bandit18.html), [Bandit level 19](https://overthewire.org/wargames/bandit/bandit19.html), [Bandit level 20](https://overthewire.org/wargames/bandit/bandit20.html)
- [ ] **Day 47: Terminal comfort** (Learn)
  - Do: Learn tmux basics and one text editor well.
  - Done when: You can split the terminal and edit without a mouse.
  - Links: [pwn.college: terminal multiplexing](https://pwn.college/linux-luminarium/terminal-multiplexing/)
- [ ] **Day 48: More Bandit** (Attack lab)
  - Do: Play Bandit levels 21 to 25, which cover scheduled jobs and scripting.
  - Done when: Bandit level 25 is reached.
  - Links: [Bandit level 21](https://overthewire.org/wargames/bandit/bandit21.html), [Bandit level 22](https://overthewire.org/wargames/bandit/bandit22.html), [Bandit level 23](https://overthewire.org/wargames/bandit/bandit23.html), [Bandit level 24](https://overthewire.org/wargames/bandit/bandit24.html), [Bandit level 25](https://overthewire.org/wargames/bandit/bandit25.html)
- [ ] **Day 49: Explain it simply** (Learn)
  - Do: Without notes, write what happens from typing a URL to seeing the page.
  - Done when: Your page covers DNS, TCP, TLS, HTTP and rendering.
  - Links: [MDN: HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)
- [ ] **Day 50: Checkpoint 1** (Make)
  - Do: Score yourself 0 to 2 on Linux, networking, HTTP, Python and Git. Re-do one day for anything at 0.
  - Done when: Every score is 1 or higher.
  - Links: [Notes repo](https://github.com/)
- **Week 10 quiz**
  1. What makes a scheduled job dangerous? *Answer: If others can edit the script, they can run code as the job's user.*
  2. Name the layers involved in loading a web page. *Answer: DNS, TCP, TLS, HTTP, then the browser drawing the page.*
  - Say aloud, as in an interview: Why do you want to work in security?

### Phase 2: Web security

Find web flaws in labs, then write the code that prevents them.

**You finish with:** A security review and fixes for one of your own JavaScript projects.

**Optional weekend challenge:** [Solve one Juice Shop challenge](https://pwning.owasp-juice.shop/)

#### Week 11: Tools and access control

- [ ] **Day 51: Burp Suite** (Learn)
  - Do: Install the free Community edition and intercept a request to a lab.
  - Done when: You can send one request to Repeater and change it.
  - Links: [Burp: getting started](https://portswigger.net/burp/documentation/desktop/getting-started)
- [ ] **Day 52: The OWASP Top 10** (Learn)
  - Do: Read the 2025 list and match each item to something you have built.
  - Done when: You have one example for each of the ten.
  - Links: [OWASP Top 10](https://top10.owasp.org/2025/)
- [ ] **Day 53: Broken access control** (Attack lab)
  - Do: Read the topic, then do the two admin page labs.
  - Done when: Both labs are solved.
  - Links: [Read: Unprotected functionality](https://portswigger.net/web-security/access-control#2B86324A38656A397CA7B5C56EDC619C), [Lab: unprotected admin functionality](https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality), [Lab: unprotected admin functionality with unpredictable url](https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality-with-unpredictable-url)
- [ ] **Day 54: Accessing other people's data** (Attack lab)
  - Do: Do the three labs on changing identifiers.
  - Done when: All three are solved and you can define IDOR.
  - Links: [Read: Horizontal privilege escalation](https://portswigger.net/web-security/access-control#32497DA2008417AED31915AF869585B0), [Lab: user id controlled by request parameter](https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter), [Lab: user id controlled by request parameter with unpredictable user ids](https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-unpredictable-user-ids), [Lab: insecure direct object references](https://portswigger.net/web-security/access-control/lab-insecure-direct-object-references)
- [ ] **Day 55: Fix access control** (Defend)
  - Do: Write Express middleware that checks ownership on every request, and test it.
  - Done when: A test proves user A cannot read user B's record.
  - Links: [OWASP: Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **Week 11 quiz**
  1. What is an IDOR? *Answer: Changing an ID in a request returns someone else's data because the server does not check ownership.*
  2. Where must access checks happen? *Answer: On the server, on every request.*
  - Say aloud, as in an interview: How would you test whether one user can see another user's data?

#### Week 12: SQL injection

- [ ] **Day 56: First SQL injection** (Attack lab)
  - Do: Read the topic and do the first two labs.
  - Done when: You can explain why joining strings into SQL is unsafe.
  - Links: [Read: Retrieving hidden data](https://portswigger.net/web-security/sql-injection#AC218C86FE25180B642A5EABD7F21A27), [Read: Subverting application logic](https://portswigger.net/web-security/sql-injection#C228DC35A0860B89B87728F454CA7E06), [Lab: retrieve hidden data](https://portswigger.net/web-security/sql-injection/lab-retrieve-hidden-data), [Lab: login bypass](https://portswigger.net/web-security/sql-injection/lab-login-bypass)
- [ ] **Day 57: Reading other tables** (Attack lab)
  - Do: Do the union labs in order.
  - Done when: You can explain why column counts matter.
  - Links: [Read: Determining the number of columns required](https://portswigger.net/web-security/sql-injection/union-attacks#3D64915DC76F7B5964D74ED50F145F86), [Lab: determine number of columns](https://portswigger.net/web-security/sql-injection/union-attacks/lab-determine-number-of-columns), [Lab: find column containing text](https://portswigger.net/web-security/sql-injection/union-attacks/lab-find-column-containing-text), [Lab: retrieve data from other tables](https://portswigger.net/web-security/sql-injection/union-attacks/lab-retrieve-data-from-other-tables)
- [ ] **Day 58: When nothing is shown** (Attack lab)
  - Do: Do two blind injection labs.
  - Done when: You can explain how a yes or no answer leaks data.
  - Links: [Read: Exploiting blind SQL injection by triggering conditional responses](https://portswigger.net/web-security/sql-injection/blind#23783E879D00890B1E6C5535CB95AFFB), [Lab: conditional responses](https://portswigger.net/web-security/sql-injection/blind/lab-conditional-responses), [Lab: time delays](https://portswigger.net/web-security/sql-injection/blind/lab-time-delays)
- [ ] **Day 59: Fix SQL injection** (Defend)
  - Do: Build a small Node login with a vulnerable query, fix it with parameters, and add a test.
  - Done when: The test fails on the old code and passes on the new.
  - Links: [OWASP: SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [OWASP: Query Parameterization](https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html)
- [ ] **Day 60: NoSQL injection** (Attack lab)
  - Do: Do two labs, then note how the fix differs from SQL.
  - Done when: Both are solved.
  - Links: [Read: Types of NoSQL injection](https://portswigger.net/web-security/nosql-injection#DD3BBFDDC5ECEA0BD2A8053B1EF2EFED), [Lab: nosql injection detection](https://portswigger.net/web-security/nosql-injection/lab-nosql-injection-detection), [Lab: nosql injection bypass authentication](https://portswigger.net/web-security/nosql-injection/lab-nosql-injection-bypass-authentication)
- **Week 12 quiz**
  1. What is the main fix for SQL injection? *Answer: Parameterised queries, so input is never read as SQL.*
  2. What makes an injection blind? *Answer: The page shows no data, so answers come from behaviour or timing.*
  - Say aloud, as in an interview: Explain SQL injection to a developer who has never heard of it.

#### Week 13: Cross-site scripting

- [ ] **Day 61: Reflected and stored XSS** (Attack lab)
  - Do: Read the topic and do the two basic labs.
  - Done when: You can explain the difference between the two.
  - Links: [Read: Reflected cross-site scripting](https://portswigger.net/web-security/cross-site-scripting#reflected-cross-site-scripting), [Read: Stored cross-site scripting](https://portswigger.net/web-security/cross-site-scripting#stored-cross-site-scripting), [Lab: html context nothing encoded](https://portswigger.net/web-security/cross-site-scripting/reflected/lab-html-context-nothing-encoded), [Lab: html context nothing encoded](https://portswigger.net/web-security/cross-site-scripting/stored/lab-html-context-nothing-encoded)
- [ ] **Day 62: DOM XSS** (Attack lab)
  - Do: Do three labs that follow data from a source to a sink.
  - Done when: You can name three dangerous sinks.
  - Links: [Read: How to test for DOM-based cross-site scripting](https://portswigger.net/web-security/cross-site-scripting/dom-based#how-to-test-for-dom-based-cross-site-scripting), [Lab: document write sink](https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-document-write-sink), [Lab: innerhtml sink](https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-innerhtml-sink), [Lab: jquery href attribute sink](https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-jquery-href-attribute-sink)
- [ ] **Day 63: Context matters** (Attack lab)
  - Do: Do three labs where the input lands in attributes and scripts.
  - Done when: You can explain why one encoding does not fit every place.
  - Links: [Read: XSS in HTML tag attributes](https://portswigger.net/web-security/cross-site-scripting/contexts#xss-in-html-tag-attributes), [Read: XSS into JavaScript](https://portswigger.net/web-security/cross-site-scripting/contexts#xss-into-javascript), [Lab: attribute angle brackets html encoded](https://portswigger.net/web-security/cross-site-scripting/contexts/lab-attribute-angle-brackets-html-encoded), [Lab: href attribute double quotes html encoded](https://portswigger.net/web-security/cross-site-scripting/contexts/lab-href-attribute-double-quotes-html-encoded), [Lab: javascript string angle brackets html encoded](https://portswigger.net/web-security/cross-site-scripting/contexts/lab-javascript-string-angle-brackets-html-encoded)
- [ ] **Day 64: Fix XSS** (Defend)
  - Do: Search one of your JS projects for innerHTML and similar sinks, and replace them safely.
  - Done when: Every unsafe sink is fixed or justified in a comment.
  - Links: [OWASP: Cross Site Scripting Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), [OWASP: DOM based XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
- [ ] **Day 65: Content Security Policy** (Defend)
  - Do: Add a strict policy to the project and fix what breaks.
  - Done when: The app works with no unsafe-inline scripts.
  - Links: [MDN: CSP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP), [OWASP: Content Security Policy](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)
- **Week 13 quiz**
  1. How do stored and reflected XSS differ? *Answer: Stored is saved and affects everyone who views it. Reflected needs the victim to open a crafted request.*
  2. Does a CSP replace output encoding? *Answer: No. It limits the damage if encoding fails.*
  - Say aloud, as in an interview: A developer says React makes XSS impossible. What do you say?

#### Week 14: Login and sessions

- [ ] **Day 66: Password login flaws** (Attack lab)
  - Do: Do two labs on username enumeration.
  - Done when: You can explain how small differences leak accounts.
  - Links: [Read: Username enumeration](https://portswigger.net/web-security/authentication/password-based#8370E0EC76B027B30C7F6B9F803E5005), [Lab: username enumeration via different responses](https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-different-responses), [Lab: username enumeration via subtly different responses](https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-subtly-different-responses)
- [ ] **Day 67: Two-factor flaws** (Attack lab)
  - Do: Do two labs where the second step is checked badly.
  - Done when: Both are solved.
  - Links: [Read: Bypassing two-factor authentication](https://portswigger.net/web-security/authentication/multi-factor#341355F85FB1270A260DA4883394E3A4), [Lab: 2fa simple bypass](https://portswigger.net/web-security/authentication/multi-factor/lab-2fa-simple-bypass), [Lab: 2fa broken logic](https://portswigger.net/web-security/authentication/multi-factor/lab-2fa-broken-logic)
- [ ] **Day 68: Password reset flaws** (Attack lab)
  - Do: Do the reset lab and the stay-logged-in cookie lab.
  - Done when: You can list four rules for a safe reset link.
  - Links: [Read: Resetting user passwords](https://portswigger.net/web-security/authentication/other-mechanisms#BEE02756694BE0A30739E198BE821080), [Lab: password reset broken logic](https://portswigger.net/web-security/authentication/other-mechanisms/lab-password-reset-broken-logic), [Lab: brute forcing a stay logged in cookie](https://portswigger.net/web-security/authentication/other-mechanisms/lab-brute-forcing-a-stay-logged-in-cookie)
- [ ] **Day 69: Build login properly** (Defend)
  - Do: Build password login with strong hashing, rate limiting and generic errors.
  - Done when: Tests cover lockout and identical error messages.
  - Links: [OWASP: Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), [OWASP: Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [ ] **Day 70: Build sessions properly** (Defend)
  - Do: Add secure cookies, rotation at login and real logout.
  - Done when: An old session cookie fails after logout.
  - Links: [OWASP: Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- **Week 14 quiz**
  1. Why use argon2 or bcrypt for passwords and not SHA-256? *Answer: They are slow and salted on purpose, so guessing is expensive.*
  2. Why change the session ID at login? *Answer: So an ID planted before login cannot be used afterwards.*
  - Say aloud, as in an interview: Design a safe password reset.

#### Week 15: Requests the user did not intend

- [ ] **Day 71: CSRF** (Attack lab)
  - Do: Read the topic and do three labs.
  - Done when: You can explain why the browser sends cookies.
  - Links: [Read: How does CSRF work?](https://portswigger.net/web-security/csrf#FF84A57D1944422E4766E6F8A7BFE481), [Lab: no defenses](https://portswigger.net/web-security/csrf/lab-no-defenses), [Lab: token validation depends on request method](https://portswigger.net/web-security/csrf/bypassing-token-validation/lab-token-validation-depends-on-request-method), [Lab: token not tied to user session](https://portswigger.net/web-security/csrf/bypassing-token-validation/lab-token-not-tied-to-user-session)
- [ ] **Day 72: SameSite cookies** (Attack lab)
  - Do: Do the SameSite bypass lab.
  - Done when: You can compare Strict, Lax and None.
  - Links: [Read: How does SameSite work?](https://portswigger.net/web-security/csrf/bypassing-samesite-restrictions#BFC0EFC88CCA0CB42E67A37EEA938803), [Lab: samesite lax bypass via method override](https://portswigger.net/web-security/csrf/bypassing-samesite-restrictions/lab-samesite-lax-bypass-via-method-override)
- [ ] **Day 73: CORS** (Attack lab)
  - Do: Do two labs on trusting the wrong origins.
  - Done when: You can explain what CORS does and does not protect.
  - Links: [Read: Server-generated ACAO header from client-specified Origin header](https://portswigger.net/web-security/cors#18035EA42F127E96E6EEE737E4E02236), [Lab: basic origin reflection attack](https://portswigger.net/web-security/cors/lab-basic-origin-reflection-attack), [Lab: null origin whitelisted attack](https://portswigger.net/web-security/cors/lab-null-origin-whitelisted-attack)
- [ ] **Day 74: Clickjacking** (Attack lab)
  - Do: Do two labs, then add frame protection to your own app.
  - Done when: Your app refuses to load in a frame.
  - Links: [Read: How to construct a basic clickjacking attack](https://portswigger.net/web-security/clickjacking#443EA83CD44C9BC5B2A0C8C9C648705F), [Lab: basic csrf protected](https://portswigger.net/web-security/clickjacking/lab-basic-csrf-protected), [Lab: prefilled form input](https://portswigger.net/web-security/clickjacking/lab-prefilled-form-input)
- [ ] **Day 75: Fix cross-site issues** (Defend)
  - Do: Add CSRF protection, SameSite cookies and strict CORS to your Node app.
  - Done when: Tests prove a cross-site request is rejected.
  - Links: [OWASP: Cross Site Request Forgery Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), [OWASP: HTTP Headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
- **Week 15 quiz**
  1. Why does CSRF work? *Answer: The browser attaches cookies to requests even when another site caused them.*
  2. Does CORS protect the server from requests? *Answer: No. It controls which sites may read the response in a browser.*
  - Say aloud, as in an interview: How do XSS and CSRF differ?

#### Week 16: Server-side flaws

- [ ] **Day 76: Path traversal** (Attack lab)
  - Do: Read the topic and do three labs.
  - Done when: You can explain why filtering ../ is not enough.
  - Links: [Read: Common obstacles to exploiting path traversal vulnerabilities](https://portswigger.net/web-security/file-path-traversal#32B7EF0938E6D35F3700BD6A43527ED7), [Lab: simple](https://portswigger.net/web-security/file-path-traversal/lab-simple), [Lab: sequences stripped non recursively](https://portswigger.net/web-security/file-path-traversal/lab-sequences-stripped-non-recursively), [Lab: validate start of path](https://portswigger.net/web-security/file-path-traversal/lab-validate-start-of-path)
- [ ] **Day 77: Command injection** (Attack lab)
  - Do: Do two labs.
  - Done when: You can name a safe alternative to running a shell command.
  - Links: [Read: Injecting OS commands](https://portswigger.net/web-security/os-command-injection#C8EBDDF478D0E5C2C9C015F094C08018), [Lab: simple](https://portswigger.net/web-security/os-command-injection/lab-simple), [Lab: blind time delays](https://portswigger.net/web-security/os-command-injection/lab-blind-time-delays)
- [ ] **Day 78: File upload** (Attack lab)
  - Do: Do three labs on weak upload checks.
  - Done when: You can list five checks for a safe upload.
  - Links: [Read: What are file upload vulnerabilities?](https://portswigger.net/web-security/file-upload#D783559E359BB6EC29FA82A7191BC676), [Lab: file upload remote code execution via web shell upload](https://portswigger.net/web-security/file-upload/lab-file-upload-remote-code-execution-via-web-shell-upload), [Lab: file upload web shell upload via content type restriction bypass](https://portswigger.net/web-security/file-upload/lab-file-upload-web-shell-upload-via-content-type-restriction-bypass), [Lab: file upload web shell upload via path traversal](https://portswigger.net/web-security/file-upload/lab-file-upload-web-shell-upload-via-path-traversal)
- [ ] **Day 79: Fix file handling** (Defend)
  - Do: Build an upload endpoint that checks type and size, renames files and stores them outside the web root.
  - Done when: Your tests reject a renamed script and a huge file.
  - Links: [OWASP: File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), [OWASP: Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- [ ] **Day 80: Replace shell calls** (Defend)
  - Do: Write a Node endpoint that calls a program safely, with an allow-list.
  - Done when: Special characters in input have no effect.
  - Links: [OWASP: OS Command Injection Defense](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html), [OWASP: Nodejs Security](https://cheatsheetseries.owasp.org/cheatsheets/Nodejs_Security_Cheat_Sheet.html)
- **Week 16 quiz**
  1. Why is removing ../ a weak fix for path traversal? *Answer: Encodings and nested patterns get past it. Resolve the path and check that it stays in the allowed folder.*
  2. What is the safest way to call another program? *Answer: Without a shell, passing arguments as a list, with an allow-list.*
  - Say aloud, as in an interview: How would you design a file upload feature?

#### Week 17: SSRF and XML

- [ ] **Day 81: SSRF** (Attack lab)
  - Do: Read the topic and do two labs.
  - Done when: You can explain why the server is a useful middleman.
  - Links: [Read: SSRF attacks against the server](https://portswigger.net/web-security/ssrf#436028183561A17E1875B0DD79536D05), [Lab: basic ssrf against localhost](https://portswigger.net/web-security/ssrf/lab-basic-ssrf-against-localhost), [Lab: basic ssrf against backend system](https://portswigger.net/web-security/ssrf/lab-basic-ssrf-against-backend-system)
- [ ] **Day 82: Weak SSRF filters** (Attack lab)
  - Do: Do the blacklist and open redirect labs.
  - Done when: You can explain why blocklists fail.
  - Links: [Read: Circumventing common SSRF defenses](https://portswigger.net/web-security/ssrf#E569B87E6B88D63C4F7CFCAFCAEE30BE), [Lab: ssrf with blacklist filter](https://portswigger.net/web-security/ssrf/lab-ssrf-with-blacklist-filter), [Lab: ssrf filter bypass via open redirection](https://portswigger.net/web-security/ssrf/lab-ssrf-filter-bypass-via-open-redirection)
- [ ] **Day 83: Fix SSRF** (Defend)
  - Do: Write a URL fetcher that resolves the address, blocks private ranges and refuses redirects.
  - Done when: Tests block localhost, private IPs and redirects.
  - Links: [OWASP: Server Side Request Forgery Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
- [ ] **Day 84: XML external entities** (Attack lab)
  - Do: Do two labs.
  - Done when: You can say which parser setting causes the problem.
  - Links: [Read: Exploiting XXE to retrieve files](https://portswigger.net/web-security/xxe#exploiting-xxe-to-retrieve-files), [Lab: exploiting xxe to retrieve files](https://portswigger.net/web-security/xxe/lab-exploiting-xxe-to-retrieve-files), [Lab: exploiting xxe to perform ssrf](https://portswigger.net/web-security/xxe/lab-exploiting-xxe-to-perform-ssrf)
- [ ] **Day 85: Fix XML parsing** (Defend)
  - Do: Configure one Python and one Node XML parser safely.
  - Done when: A file-reading test document returns nothing.
  - Links: [OWASP: XML External Entity Prevention](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html)
- **Week 17 quiz**
  1. Why is SSRF serious in the cloud? *Answer: The server can reach internal services, including metadata that may hand out credentials.*
  2. What setting stops most XXE? *Answer: Turning off external entities and document type definitions.*
  - Say aloud, as in an interview: A feature must fetch a URL that the user gives. How do you make it safe?

#### Week 18: APIs and business logic

- [ ] **Day 86: API testing** (Attack lab)
  - Do: Read the topic and do three labs.
  - Done when: You can explain mass assignment.
  - Links: [Read: API recon](https://portswigger.net/web-security/api-testing#05287D4E0692FECA299F611395B50D40), [Read: Mass assignment vulnerabilities](https://portswigger.net/web-security/api-testing#14C8F8E6E355B1101784F9B41B55D453), [Lab: exploiting api endpoint using documentation](https://portswigger.net/web-security/api-testing/lab-exploiting-api-endpoint-using-documentation), [Lab: exploiting unused api endpoint](https://portswigger.net/web-security/api-testing/lab-exploiting-unused-api-endpoint), [Lab: exploiting mass assignment vulnerability](https://portswigger.net/web-security/api-testing/lab-exploiting-mass-assignment-vulnerability)
- [ ] **Day 87: OWASP API risks** (Learn)
  - Do: Read the API project and compare it with the web Top 10.
  - Done when: You wrote down three risks that are special to APIs.
  - Links: [OWASP API Security](https://owasp.org/projects/api-security-project), [OWASP: REST Security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
- [ ] **Day 88: Business logic flaws** (Attack lab)
  - Do: Do three labs about bad assumptions.
  - Done when: You can explain why scanners miss these.
  - Links: [Read: How do business logic vulnerabilities arise?](https://portswigger.net/web-security/logic-flaws#how-do-business-logic-vulnerabilities-arise), [Lab: logic flaws excessive trust in client side controls](https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-excessive-trust-in-client-side-controls), [Lab: logic flaws high level](https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-high-level), [Lab: logic flaws flawed enforcement of business rules](https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-flawed-enforcement-of-business-rules)
- [ ] **Day 89: Race conditions** (Attack lab)
  - Do: Read the topic and do the limit overrun lab.
  - Done when: You can draw the timing gap.
  - Links: [Read: Limit overrun race conditions](https://portswigger.net/web-security/race-conditions#49054CD54C1754241233C462BA95B032), [Lab: race conditions limit overrun](https://portswigger.net/web-security/race-conditions/lab-race-conditions-limit-overrun)
- [ ] **Day 90: Fix logic and races** (Defend)
  - Do: Build a coupon endpoint that cannot be used twice, even with parallel requests.
  - Done when: Fifty parallel requests redeem it once.
  - Links: [OWASP: Abuse Case](https://cheatsheetseries.owasp.org/cheatsheets/Abuse_Case_Cheat_Sheet.html), [OWASP: Transaction Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html)
- **Week 18 quiz**
  1. What is mass assignment? *Answer: The API accepts fields the user should not control, such as isAdmin.*
  2. Why do scanners miss logic flaws? *Answer: Every request looks valid. Only the business meaning is wrong.*
  - Say aloud, as in an interview: How would you stop a coupon from being used twice?

#### Week 19: Tokens and modern APIs

- [ ] **Day 91: JSON Web Tokens** (Attack lab)
  - Do: Do three labs.
  - Done when: You can explain signature, header and claims.
  - Links: [Read: Exploiting flawed JWT signature verification](https://portswigger.net/web-security/jwt#exploiting-flawed-jwt-signature-verification), [Lab: jwt authentication bypass via unverified signature](https://portswigger.net/web-security/jwt/lab-jwt-authentication-bypass-via-unverified-signature), [Lab: jwt authentication bypass via flawed signature verification](https://portswigger.net/web-security/jwt/lab-jwt-authentication-bypass-via-flawed-signature-verification), [Lab: jwt authentication bypass via weak signing key](https://portswigger.net/web-security/jwt/lab-jwt-authentication-bypass-via-weak-signing-key)
- [ ] **Day 92: Verify tokens properly** (Defend)
  - Do: Write token checks with a fixed algorithm, expiry, issuer and audience.
  - Done when: Four different bad tokens are rejected in tests.
  - Links: [OWASP: JSON Web Token for Java](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html), [JWT debugger](https://www.jwt.io/)
- [ ] **Day 93: OAuth** (Attack lab)
  - Do: Read the topic slowly and do two labs.
  - Done when: You can draw the authorization code flow.
  - Links: [Read: How does OAuth 2.0 work?](https://portswigger.net/web-security/oauth#how-does-oauth-2-0-work), [Read: Improper implementation of the implicit grant type](https://portswigger.net/web-security/oauth#improper-implementation-of-the-implicit-grant-type), [Lab: oauth authentication bypass via oauth implicit flow](https://portswigger.net/web-security/oauth/lab-oauth-authentication-bypass-via-oauth-implicit-flow), [Lab: oauth forced oauth profile linking](https://portswigger.net/web-security/oauth/lab-oauth-forced-oauth-profile-linking)
- [ ] **Day 94: OAuth done right** (Defend)
  - Do: Read the current best practice and write a ten-point review checklist.
  - Done when: The checklist covers PKCE, state and redirect URIs.
  - Links: [RFC 9700](https://www.rfc-editor.org/info/rfc9700/), [OWASP: OAuth2](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html)
- [ ] **Day 95: GraphQL** (Attack lab)
  - Do: Do two labs, then note how to limit query depth.
  - Done when: Both are solved.
  - Links: [Read: Discovering schema information](https://portswigger.net/web-security/graphql#3CC9262F435EC2811CD2D829F9F81DF9), [Lab: graphql reading private posts](https://portswigger.net/web-security/graphql/lab-graphql-reading-private-posts), [Lab: graphql accidental field exposure](https://portswigger.net/web-security/graphql/lab-graphql-accidental-field-exposure), [OWASP: GraphQL](https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html)
- **Week 19 quiz**
  1. Is a JWT payload secret? *Answer: No. It is encoded, not encrypted. The signature only stops changes.*
  2. What does PKCE protect? *Answer: A stolen authorization code, because the thief lacks the matching secret.*
  - Say aloud, as in an interview: Sessions or JWTs: which would you choose, and why?

#### Week 20: Deeper server-side topics

- [ ] **Day 96: Template injection** (Attack lab)
  - Do: Read the topic and do the basic lab.
  - Done when: You can explain data versus template.
  - Links: [Read: Constructing a server-side template injection attack](https://portswigger.net/web-security/server-side-template-injection#constructing-a-server-side-template-injection-attack), [Lab: server side template injection basic](https://portswigger.net/web-security/server-side-template-injection/exploiting/lab-server-side-template-injection-basic)
- [ ] **Day 97: Insecure deserialization** (Attack lab)
  - Do: Do the first two labs.
  - Done when: You can explain why untrusted objects are dangerous.
  - Links: [Read: How to exploit insecure deserialization vulnerabilities](https://portswigger.net/web-security/deserialization#how-to-exploit-insecure-deserialization-vulnerabilities), [Lab: deserialization modifying serialized objects](https://portswigger.net/web-security/deserialization/exploiting/lab-deserialization-modifying-serialized-objects), [Lab: deserialization modifying serialized data types](https://portswigger.net/web-security/deserialization/exploiting/lab-deserialization-modifying-serialized-data-types)
- [ ] **Day 98: Fix deserialization** (Defend)
  - Do: Replace a Python pickle example with JSON and a schema check.
  - Done when: Unexpected fields are rejected.
  - Links: [OWASP: Deserialization](https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html)
- [ ] **Day 99: Prototype pollution** (Attack lab)
  - Do: A JavaScript-specific flaw. Do two labs.
  - Done when: You can explain __proto__ to another student.
  - Links: [Read: How do prototype pollution vulnerabilities arise?](https://portswigger.net/web-security/prototype-pollution#4610C7A249DBAF927D8FB2C2F714B3C1), [Lab: prototype pollution dom xss via client side prototype pollution](https://portswigger.net/web-security/prototype-pollution/client-side/lab-prototype-pollution-dom-xss-via-client-side-prototype-pollution), [Lab: privilege escalation via server side prototype pollution](https://portswigger.net/web-security/prototype-pollution/server-side/lab-privilege-escalation-via-server-side-prototype-pollution)
- [ ] **Day 100: Fix prototype pollution** (Defend)
  - Do: Find a deep-merge in your projects or dependencies and make it safe.
  - Done when: A polluting input leaves Object.prototype unchanged.
  - Links: [OWASP: Prototype Pollution Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.html)
- **Week 20 quiz**
  1. Why is pickle unsafe for untrusted data? *Answer: Loading it can run code.*
  2. What does prototype pollution change? *Answer: Properties shared by all JavaScript objects.*
  - Say aloud, as in an interview: Tell me about a dangerous default in a language you know.

#### Week 21: Caches, hosts and proxies

- [ ] **Day 101: Information leaks** (Attack lab)
  - Do: Do three labs.
  - Done when: You can list five things that should never reach production.
  - Links: [Read: Examples of information disclosure](https://portswigger.net/web-security/information-disclosure#examples-of-information-disclosure), [Lab: infoleak in error messages](https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-in-error-messages), [Lab: infoleak on debug page](https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-on-debug-page), [Lab: infoleak in version control history](https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-in-version-control-history)
- [ ] **Day 102: Host header trust** (Attack lab)
  - Do: Do two labs.
  - Done when: You can explain where apps wrongly trust Host.
  - Links: [Read: Exploiting HTTP Host header vulnerabilities](https://portswigger.net/web-security/host-header#exploiting-http-host-header-vulnerabilities), [Lab: host header basic password reset poisoning](https://portswigger.net/web-security/host-header/exploiting/password-reset-poisoning/lab-host-header-basic-password-reset-poisoning), [Lab: host header authentication bypass](https://portswigger.net/web-security/host-header/exploiting/lab-host-header-authentication-bypass)
- [ ] **Day 103: Web cache poisoning** (Attack lab)
  - Do: Read the topic and do two labs.
  - Done when: You can define a cache key.
  - Links: [Read: Constructing a web cache poisoning attack](https://portswigger.net/web-security/web-cache-poisoning#constructing-a-web-cache-poisoning-attack), [Lab: web cache poisoning with an unkeyed header](https://portswigger.net/web-security/web-cache-poisoning/exploiting-design-flaws/lab-web-cache-poisoning-with-an-unkeyed-header), [Lab: web cache poisoning with an unkeyed cookie](https://portswigger.net/web-security/web-cache-poisoning/exploiting-design-flaws/lab-web-cache-poisoning-with-an-unkeyed-cookie)
- [ ] **Day 104: Web cache deception** (Attack lab)
  - Do: Do the path mapping lab.
  - Done when: You can explain how it differs from poisoning.
  - Links: [Read: Path mapping discrepancies](https://portswigger.net/web-security/web-cache-deception#3861ACE8843F2F3413822EDCC7CDEA07), [Lab: wcd exploiting path mapping](https://portswigger.net/web-security/web-cache-deception/lab-wcd-exploiting-path-mapping)
- [ ] **Day 105: Safe caching** (Defend)
  - Do: Write cache rules for a site with both public and private pages.
  - Done when: Private pages are sent with no-store.
  - Links: [OWASP: HTTP Headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
- **Week 21 quiz**
  1. What is a cache key? *Answer: The parts of a request that the cache uses to decide whether two requests are the same.*
  2. How does cache deception differ from poisoning? *Answer: Deception makes the cache store a victim's private page. Poisoning makes it serve harmful content to others.*
  - Say aloud, as in an interview: What should never appear in a production error message?

#### Week 22: Request smuggling and WebSockets

- [ ] **Day 106: WebSockets** (Attack lab)
  - Do: Do the two labs.
  - Done when: You can explain what a WebSocket needs that a normal page has already.
  - Links: [Read: Manipulating WebSocket traffic](https://portswigger.net/web-security/websockets#AC2008CD6312130C882A78059A838241), [Lab: manipulating messages to exploit vulnerabilities](https://portswigger.net/web-security/websockets/lab-manipulating-messages-to-exploit-vulnerabilities), [Lab: manipulating handshake to exploit vulnerabilities](https://portswigger.net/web-security/websockets/lab-manipulating-handshake-to-exploit-vulnerabilities)
- [ ] **Day 107: Request smuggling theory** (Learn)
  - Do: Read the topic and draw how two servers can disagree about one request.
  - Done when: Your drawing shows both length headers.
  - Links: [Read: How do HTTP request smuggling vulnerabilities arise?](https://portswigger.net/web-security/request-smuggling#how-do-http-request-smuggling-vulnerabilities-arise)
- [ ] **Day 108: Request smuggling labs** (Attack lab)
  - Do: Do the two basic labs.
  - Done when: Both are solved.
  - Links: [Read: CL.TE vulnerabilities](https://portswigger.net/web-security/request-smuggling#cl-te-vulnerabilities), [Read: TE.CL vulnerabilities](https://portswigger.net/web-security/request-smuggling#te-cl-vulnerabilities), [Lab: basic cl te](https://portswigger.net/web-security/request-smuggling/lab-basic-cl-te), [Lab: basic te cl](https://portswigger.net/web-security/request-smuggling/lab-basic-te-cl)
- [ ] **Day 109: Preventing smuggling** (Defend)
  - Do: Read the research on ending HTTP/1.1 between servers and write a one-page recommendation.
  - Done when: Your page explains why HTTP/2 end to end helps.
  - Links: [PortSwigger research: HTTP/1.1](https://portswigger.net/research/http1-must-die)
- [ ] **Day 110: Catch-up day** (Make)
  - Do: Finish one lab you gave up on, without a walkthrough.
  - Done when: One old lab is solved.
  - Links: [All labs](https://portswigger.net/web-security/all-labs)
- **Week 22 quiz**
  1. What causes request smuggling? *Answer: Two servers disagree about where one request ends.*
  2. What reduces it most? *Answer: HTTP/2 end to end, or servers that reject ambiguous requests.*
  - Say aloud, as in an interview: Tell me about something hard you learned recently.

#### Week 23: Project 3: review your own app

- [ ] **Day 111: Map the app** (Make)
  - Do: Pick one of your JavaScript projects. Draw its users, data, entry points and trust boundaries.
  - Done when: The diagram is in the repo.
  - Links: [OWASP: Threat Modeling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)
- [ ] **Day 112: Test it methodically** (Make)
  - Do: Use the OWASP testing guide on your own local copy. Check login and access control first.
  - Done when: You have a list of findings with evidence.
  - Links: [OWASP testing guide](https://wstg.owasp.org/stable/)
- [ ] **Day 113: Check dependencies and secrets** (Make)
  - Do: Run a dependency scanner and a secret scanner on it.
  - Done when: Every result is fixed or explained.
  - Links: [GitHub: osv-scanner](https://github.com/google/osv-scanner), [GitHub: gitleaks](https://github.com/gitleaks/gitleaks)
- [ ] **Day 114: Fix and prove it** (Defend)
  - Do: Fix the top five findings, each with a test.
  - Done when: Five tests fail on the old version and pass now.
  - Links: [OWASP: Nodejs Security](https://cheatsheetseries.owasp.org/cheatsheets/Nodejs_Security_Cheat_Sheet.html)
- [ ] **Day 115: Write the report** (Make)
  - Do: Write a short report: summary, risk, evidence, fix. Compare with public examples.
  - Done when: The report is something you could show an interviewer.
  - Links: [Public reports](https://github.com/juliocesarfort/public-pentesting-reports)
- **Week 23 quiz**
  1. What belongs in a finding? *Answer: Title, severity, steps to reproduce, impact and fix.*
  2. Why write a test for a security fix? *Answer: It proves the fix works and stops the bug from coming back.*
  - Say aloud, as in an interview: Walk me through a vulnerability you found and fixed.

#### Week 24: Web checkpoint

- [ ] **Day 116: Mystery lab** (Attack lab)
  - Do: Do two mystery labs, which do not tell you the topic.
  - Done when: Two are solved, or you know exactly where you got stuck.
  - Links: [Mystery lab](https://portswigger.net/web-security/mystery-lab-challenge)
- [ ] **Day 117: A whole vulnerable shop** (Attack lab)
  - Do: Run OWASP Juice Shop in Docker on your Mac and solve five challenges.
  - Done when: Five are solved.
  - Links: [GitHub: juice-shop](https://github.com/juice-shop/juice-shop), [Juice Shop guide](https://pwning.owasp-juice.shop/)
- [ ] **Day 118: Juice Shop, harder** (Attack lab)
  - Do: Solve five more at a higher difficulty.
  - Done when: Ten are solved in total.
  - Links: [Juice Shop guide](https://pwning.owasp-juice.shop/)
- [ ] **Day 119: Fix the shop** (Defend)
  - Do: Pick two flaws, find them in the source and write the fix.
  - Done when: Both fixes work in your copy.
  - Links: [GitHub: juice-shop](https://github.com/juice-shop/juice-shop)
- [ ] **Day 120: Checkpoint 2** (Make)
  - Do: Explain ten web flaws aloud: cause, impact, fix and how to detect each one.
  - Done when: You can do all ten without notes.
  - Links: [OWASP Top 10](https://top10.owasp.org/2025/)
- **Week 24 quiz**
  1. Name the fixes for SQL injection, XSS and IDOR. *Answer: Parameterised queries, output encoding, and ownership checks on the server.*
  2. What should you check first in an unknown app? *Answer: Entry points, login and access control.*
  - Say aloud, as in an interview: How do you approach testing an app you have never seen?

## Level 2: Intermediate

Look inside systems and company networks, then start hands-on penetration testing.

### Phase 3: Systems and cryptography

How software breaks underneath, with only the C you need.

**You finish with:** A written crypto review and a hardened Linux server.

**Optional weekend challenge:** [Solve one Cryptopals or CryptoHack challenge](https://cryptohack.org/challenges/)

#### Week 25: Cryptography basics

- [ ] **Day 121: Encoding, hashing, encryption** (Learn)
  - Do: Do the introduction challenges.
  - Done when: You can explain the difference between the three.
  - Links: [CryptoHack: introduction](https://cryptohack.org/challenges/introduction/), [CryptoHack: general](https://cryptohack.org/challenges/general/)
- [ ] **Day 122: Hashes and passwords** (Learn)
  - Do: Read the storage guide and start the hashing challenges.
  - Done when: You can say why a fast hash is bad for passwords.
  - Links: [CryptoHack: hashes](https://cryptohack.org/challenges/hashes/), [OWASP: Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [ ] **Day 123: Symmetric encryption** (Learn)
  - Do: Start the AES challenges.
  - Done when: You can explain key, block and mode.
  - Links: [CryptoHack: aes](https://cryptohack.org/challenges/aes/)
- [ ] **Day 124: Why modes matter** (Attack lab)
  - Do: Do the ECB challenge in Cryptopals set 1.
  - Done when: You can explain why ECB leaks patterns.
  - Links: [Cryptopals set 1](https://cryptopals.com/sets/1)
- [ ] **Day 125: Use crypto safely** (Defend)
  - Do: Write Python code that encrypts a file with an authenticated mode from a well-known library.
  - Done when: A changed byte makes decryption fail.
  - Links: [Python cryptography](https://cryptography.io/en/latest/fernet/), [OWASP: Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)
- **Week 25 quiz**
  1. How do hashing and encryption differ? *Answer: Hashing is one-way. Encryption can be reversed with the key.*
  2. Why is ECB mode unsafe? *Answer: Equal blocks encrypt to equal blocks, so patterns show.*
  - Say aloud, as in an interview: How would you store sensitive data in a database?

#### Week 26: Public keys and protocols

- [ ] **Day 126: Diffie-Hellman** (Learn)
  - Do: Do the first challenges.
  - Done when: You can explain how two strangers agree on a secret.
  - Links: [CryptoHack: diffie hellman](https://cryptohack.org/challenges/diffie-hellman/)
- [ ] **Day 127: RSA** (Learn)
  - Do: Do the starter challenges.
  - Done when: You can explain public and private keys.
  - Links: [CryptoHack: rsa](https://cryptohack.org/challenges/rsa/)
- [ ] **Day 128: Elliptic curves and signatures** (Learn)
  - Do: Do the starter challenges.
  - Done when: You can explain why curve keys are shorter.
  - Links: [CryptoHack: ecc](https://cryptohack.org/challenges/ecc/)
- [ ] **Day 129: TLS configuration** (Defend)
  - Do: Generate a server configuration with Mozilla's tool and explain each line.
  - Done when: You can defend each setting.
  - Links: [Mozilla TLS generator](https://ssl-config.mozilla.org/), [OWASP: Transport Layer Security](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)
- [ ] **Day 130: Crypto review** (Make)
  - Do: Review how one of your projects stores passwords, tokens and keys.
  - Done when: A one-page review with fixes is committed.
  - Links: [OWASP: Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html), [OWASP: Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Week 26 quiz**
  1. What does Diffie-Hellman give two people? *Answer: A shared secret over a public channel. Without authentication, someone can still sit in the middle.*
  2. What does a digital signature prove? *Answer: That the holder of the private key signed this exact data.*
  - Say aloud, as in an interview: How does TLS use both public-key and symmetric encryption?

#### Week 27: How programs run

- [ ] **Day 131: First program in assembly** (Learn)
  - Do: Do the first computing module.
  - Done when: You can explain a register and a system call.
  - Links: [pwn.college: your first program](https://pwn.college/computing-101/your-first-program/)
- [ ] **Day 132: Memory** (Learn)
  - Do: Do the memory module.
  - Done when: You can explain an address and a pointer.
  - Links: [pwn.college: memory](https://pwn.college/computing-101/memory/)
- [ ] **Day 133: The stack** (Learn)
  - Do: Do the stack module and draw a function call.
  - Done when: Your drawing shows the return address.
  - Links: [pwn.college: the stack](https://pwn.college/computing-101/the-stack/)
- [ ] **Day 134: Debugging** (Learn)
  - Do: Do the debugging refresher.
  - Done when: You can set a breakpoint and read memory in GDB.
  - Links: [pwn.college: debugging refresher](https://pwn.college/computing-101/debugging-refresher/)
- [ ] **Day 135: See what the compiler does** (Make)
  - Do: Paste three small C functions into Compiler Explorer and explain the output.
  - Done when: You labelled the output of all three.
  - Links: [Compiler Explorer](https://godbolt.org/)
- **Week 27 quiz**
  1. What is stored in a stack frame? *Answer: Local variables, saved values and the return address.*
  2. What is a system call? *Answer: A request from a program to the kernel.*
  - Say aloud, as in an interview: Explain a pointer to someone who only knows Python.

#### Week 28: Memory safety for defenders

- [ ] **Day 136: Buffer overflows** (Learn)
  - Do: Read the first part of the C vulnerabilities course.
  - Done when: You can explain the cause in three sentences.
  - Links: [OST2: C vulnerabilities](https://p.ost2.fyi/courses/course-v1:OpenSecurityTraining2+Vulns1001_C-family+2023_v1/about)
- [ ] **Day 137: Protections** (Learn)
  - Do: Learn what stack canaries, ASLR and non-executable memory each stop.
  - Done when: You can match each one to what it prevents.
  - Links: [OpenSSF compiler hardening](https://best.openssf.org/Compiler-Hardening-Guides/Compiler-Options-Hardening-Guide-for-C-and-C++.html)
- [ ] **Day 138: One guided module** (Attack lab)
  - Do: Start the memory errors module and do what you can in the time.
  - Done when: You solved at least the first challenge.
  - Links: [pwn.college: binary exploitation](https://pwn.college/intro-to-cybersecurity/binary-exploitation/)
- [ ] **Day 139: Find bugs with sanitizers** (Defend)
  - Do: Compile a small buggy C program with AddressSanitizer and fix what it reports.
  - Done when: The sanitizer reports nothing after your fix.
  - Links: [AddressSanitizer](https://clang.llvm.org/docs/AddressSanitizer.html)
- [ ] **Day 140: Why memory-safe languages** (Learn)
  - Do: Read CISA's guidance and summarise it for a manager.
  - Done when: Your summary is under 200 words.
  - Links: [CISA: secure by design](https://www.cisa.gov/securebydesign)
- **Week 28 quiz**
  1. What does ASLR do? *Answer: It randomises memory addresses so attackers cannot rely on fixed ones.*
  2. What does AddressSanitizer find? *Answer: Memory bugs such as overflows and use-after-free while the program runs.*
  - Say aloud, as in an interview: Why do memory bugs still matter today?

#### Week 29: Reading unknown programs

- [ ] **Day 141: Reverse engineering basics** (Learn)
  - Do: Start the module.
  - Done when: You solved the first challenges.
  - Links: [pwn.college: reverse engineering](https://pwn.college/intro-to-cybersecurity/reverse-engineering/)
- [ ] **Day 142: Ghidra** (Learn)
  - Do: Install Ghidra and do the first lessons.
  - Done when: You opened a program and renamed three functions.
  - Links: [OST2: Ghidra](https://p.ost2.fyi/courses/course-v1:OpenSecurityTraining2+Dbg1102_IntroGhidra+2024_v2/about), [GitHub: ghidra](https://github.com/NationalSecurityAgency/ghidra)
- [ ] **Day 143: Reverse your own program** (Make)
  - Do: Compile a small C program and find its logic in Ghidra without the source.
  - Done when: Your notes match the source.
  - Links: [GitHub: ghidra](https://github.com/NationalSecurityAgency/ghidra)
- [ ] **Day 144: What a program can do** (Defend)
  - Do: Learn how capa describes the abilities of a program, and run it on a harmless one.
  - Done when: You can explain three rules it matched.
  - Links: [GitHub: capa](https://github.com/mandiant/capa)
- [ ] **Day 145: Catch-up day** (Make)
  - Do: Finish one open challenge from the last four weeks.
  - Done when: One more is solved.
  - Links: [pwn.college: introspecting](https://pwn.college/computing-101/introspecting/)
- **Week 29 quiz**
  1. What is static analysis of a program? *Answer: Studying it without running it.*
  2. Why rename functions in Ghidra? *Answer: Meaningful names record what you have understood.*
  - Say aloud, as in an interview: How would you start on a program you know nothing about?

#### Week 30: Linux security

- [ ] **Day 146: How privileges go wrong** (Attack lab)
  - Do: Read how GTFOBins works, then play Bandit levels 26 to 29.
  - Done when: You can explain why sudo rules need care.
  - Links: [GTFOBins](https://gtfobins.org/), [Bandit level 26](https://overthewire.org/wargames/bandit/bandit26.html), [Bandit level 27](https://overthewire.org/wargames/bandit/bandit27.html), [Bandit level 28](https://overthewire.org/wargames/bandit/bandit28.html), [Bandit level 29](https://overthewire.org/wargames/bandit/bandit29.html)
- [ ] **Day 147: A guided Linux room** (Attack lab)
  - Do: Do one beginner room from start to finish.
  - Done when: The room is complete and you listed each root cause.
  - Links: [TryHackMe: RootMe](https://tryhackme.com/room/rrootme)
- [ ] **Day 148: A second Linux room** (Attack lab)
  - Do: Do Vulnversity, writing the fix for each step.
  - Done when: Every step has a matching fix in your notes.
  - Links: [TryHackMe: Vulnversity](https://tryhackme.com/room/vulnversity)
- [ ] **Day 149: Harden a Linux server** (Defend)
  - Do: In a container or small VM, remove extras, limit sudo and lock down SSH.
  - Done when: You have a before and after comparison.
  - Links: [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks), [Mozilla SSH guide](https://infosec.mozilla.org/guidelines/openssh)
- [ ] **Day 150: Watch a Linux server** (Defend)
  - Do: Learn what auditd records and write three useful rules.
  - Done when: You can explain what each rule would catch.
  - Links: [GitHub: auditd](https://github.com/Neo23x0/auditd)
- **Week 30 quiz**
  1. Why can a harmless-looking sudo rule be dangerous? *Answer: Some allowed programs can start a shell or write any file.*
  2. Name three steps to harden SSH. *Answer: Keys only, no root login, and access limited to people who need it.*
  - Say aloud, as in an interview: How would you secure a new Linux server?

#### Week 31: Malware, safely

- [ ] **Day 151: Safe handling rules** (Learn)
  - Do: Read how analysts isolate samples. Never run malware on your Mac: use reports and online sandboxes only.
  - Done when: Your own safety rules are written down.
  - Links: [Any.Run](https://app.any.run/), [MalwareBazaar](https://bazaar.abuse.ch/)
- [ ] **Day 152: Read a sandbox report** (Defend)
  - Do: Do the Oski lab, which uses an existing report.
  - Done when: The lab is complete.
  - Links: [CyberDefenders: oski](https://cyberdefenders.org/blueteam-ctf-challenges/oski/)
- [ ] **Day 153: Threat intelligence lookups** (Defend)
  - Do: Do the Yellow RAT lab.
  - Done when: You can explain what a hash, a domain and an IP each tell you.
  - Links: [CyberDefenders: yellow rat](https://cyberdefenders.org/blueteam-ctf-challenges/yellow-rat/), [VirusTotal](https://www.virustotal.com/gui/)
- [ ] **Day 154: First YARA rule** (Defend)
  - Do: Read the guide and write a rule for harmless text files you made.
  - Done when: It matches your three files and nothing else in the folder.
  - Links: [YARA](https://yara.readthedocs.io/en/stable/gettingstarted.html)
- [ ] **Day 155: Better YARA rules** (Defend)
  - Do: Write a rule that needs several conditions, then test for false positives.
  - Done when: It has no false matches on your home folder.
  - Links: [YARA-X](https://virustotal.github.io/yara-x/)
- **Week 31 quiz**
  1. Why is a file hash a weak indicator? *Answer: Changing one byte changes the hash.*
  2. What makes a YARA rule good? *Answer: It matches the family through several traits and stays quiet on normal files.*
  - Say aloud, as in an interview: A user opened a strange attachment. What do you do first?

#### Week 32: Systems checkpoint

- [ ] **Day 156: Isolation** (Learn)
  - Do: Learn how sandboxes, namespaces and capabilities limit damage.
  - Done when: You can explain why a container is not a VM.
  - Links: [pwn.college: sandboxing](https://pwn.college/system-security/sandboxing/)
- [ ] **Day 157: Isolate a service** (Defend)
  - Do: Run one of your apps in Docker as non-root, read-only and with no extra capabilities.
  - Done when: It works with all three limits.
  - Links: [OWASP: Docker Security](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html)
- [ ] **Day 158: Harden and document** (Make)
  - Do: Write your Linux hardening as a script others could run.
  - Done when: It works on a fresh container.
  - Links: [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
- [ ] **Day 159: Catch-up day** (Learn)
  - Do: Finish Bandit, or anything left open.
  - Done when: Bandit is complete, or your open list is empty.
  - Links: [Bandit level 30](https://overthewire.org/wargames/bandit/bandit30.html), [Bandit level 33](https://overthewire.org/wargames/bandit/bandit33.html)
- [ ] **Day 160: Checkpoint 3** (Make)
  - Do: Explain hashing, TLS, the stack, least privilege and isolation without notes.
  - Done when: You can teach each one in two minutes.
  - Links: [Security Engineering (book)](https://www.cl.cam.ac.uk/archive/rja14/book.html)
- **Week 32 quiz**
  1. Why is a container not a virtual machine? *Answer: Containers share the host kernel.*
  2. What is least privilege? *Answer: Giving only the access needed, for only as long as it is needed.*
  - Say aloud, as in an interview: Explain defence in depth with a real example.

### Phase 4: Infrastructure and identity

How real intrusions unfold across a company, and how to break the chain.

**You finish with:** A full attack-path analysis with a hardening plan.

**Optional weekend challenge:** [Read one DFIR Report article and map it to ATT&CK](https://thedfirreport.com/)

#### Week 33: How intrusions unfold

- [ ] **Day 161: The whole chain** (Learn)
  - Do: Read the penetration testing standard's phases and the Unified Kill Chain.
  - Done when: You can place ten ATT&CK techniques in order.
  - Links: [Testing standard](https://pentest-standard.readthedocs.io/en/latest/), [Unified Kill Chain](https://www.unifiedkillchain.com/)
- [ ] **Day 162: Rules of engagement** (Learn)
  - Do: Learn what written permission must contain, then draft a one-page template.
  - Done when: Your template covers scope, dates, contacts and stop conditions.
  - Links: [Testing standard](https://pentest-standard.readthedocs.io/en/latest/)
- [ ] **Day 163: Read a real intrusion** (Defend)
  - Do: Pick one DFIR Report article and map it to ATT&CK in Navigator.
  - Done when: You exported a layer with at least ten techniques.
  - Links: [DFIR Report](https://thedfirreport.com/), [ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/)
- [ ] **Day 164: Your public footprint** (Defend)
  - Do: Search certificate logs for a domain you own, or your own username, and reduce what is exposed.
  - Done when: You removed or fixed at least one thing.
  - Links: [crt.sh](https://crt.sh/), [OWASP: Attack Surface Analysis](https://cheatsheetseries.owasp.org/cheatsheets/Attack_Surface_Analysis_Cheat_Sheet.html)
- [ ] **Day 165: Week review: break the chain** (Make)
  - Do: For the intrusion you read, name the three cheapest controls that would have stopped it.
  - Done when: Each control names the exact step it breaks.
  - Links: [D3FEND](https://d3fend.mitre.org/)
- **Week 33 quiz**
  1. What must exist before you test someone's system? *Answer: Written permission with scope, dates, contacts and stop conditions.*
  2. How do a tactic and a technique differ? *Answer: A tactic is the goal. A technique is how it is reached.*
  - Say aloud, as in an interview: Describe a real intrusion and how you would have stopped it.

#### Week 34: Guided machines

- [ ] **Day 166: Starting Point, part 1** (Attack lab)
  - Do: Do two tier 0 machines on Hack The Box.
  - Done when: Both are complete, with a fix for each.
  - Links: [HTB Starting Point](https://app.hackthebox.com/starting-point)
- [ ] **Day 167: Starting Point, part 2** (Attack lab)
  - Do: Do two more, reading the official notes only when stuck.
  - Done when: You wrote the root cause of each.
  - Links: [HTB Starting Point](https://app.hackthebox.com/starting-point)
- [ ] **Day 168: Room: Simple CTF** (Attack lab)
  - Do: Do the room and record your method, not only the answers.
  - Done when: Your notes show what you tried and why.
  - Links: [TryHackMe: Simple CTF](https://tryhackme.com/room/easyctf)
- [ ] **Day 169: Room: Pickle Rick** (Attack lab)
  - Do: Do this web-to-server room.
  - Done when: You can explain which single fix breaks the whole path.
  - Links: [TryHackMe: Pickle Rick](https://tryhackme.com/room/picklerick)
- [ ] **Day 170: Turn attacks into detections** (Defend)
  - Do: For each machine, write what logs would have shown it.
  - Done when: You have one log source and one signal per machine.
  - Links: [OWASP: Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- **Week 34 quiz**
  1. What is a root cause? *Answer: The deepest reason that, once fixed, prevents the whole problem.*
  2. Why note failed attempts? *Answer: They show your method and stop you from repeating them.*
  - Say aloud, as in an interview: What do you do when you are completely stuck?

#### Week 35: Windows for security

- [ ] **Day 171: Windows fundamentals** (Learn)
  - Do: Learn users, services, the registry and file permissions.
  - Done when: You can explain what a service account is.
  - Links: [Microsoft: service accounts](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-service-accounts), [Microsoft: Windows commands](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands)
- [ ] **Day 172: PowerShell basics** (Learn)
  - Do: Do the first PowerShell 101 chapters. PowerShell also runs on macOS.
  - Done when: You can filter and sort objects in a pipeline.
  - Links: [PowerShell 101](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/01-getting-started)
- [ ] **Day 173: Windows event logs** (Learn)
  - Do: Learn the main logs and logon types.
  - Done when: You can explain events 4624, 4625 and 4688.
  - Links: [Microsoft: event 4624](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4624), [Microsoft: events to monitor](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/appendix-l--events-to-monitor)
- [ ] **Day 174: Sysmon** (Defend)
  - Do: Read what each Sysmon event records and study a well-known configuration.
  - Done when: You can name five events and what they reveal.
  - Links: [Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon), [GitHub: sysmon-config](https://github.com/SwiftOnSecurity/sysmon-config)
- [ ] **Day 175: Search real event logs** (Defend)
  - Do: Run Hayabusa on a few public sample logs.
  - Done when: You explained three alerts in plain words.
  - Links: [GitHub: hayabusa](https://github.com/Yamato-Security/hayabusa), [GitHub: EVTX-ATTACK-SAMPLES](https://github.com/sbousseaden/EVTX-ATTACK-SAMPLES)
- **Week 35 quiz**
  1. What do events 4624 and 4625 mean? *Answer: A successful and a failed logon.*
  2. Why is process creation logging useful? *Answer: It shows what ran, who ran it and which process started it.*
  - Say aloud, as in an interview: Which Windows logs would you collect first, and why?

#### Week 36: Active Directory basics

- [ ] **Day 176: What Active Directory is** (Learn)
  - Do: Read the overview and draw a domain with users, groups and computers.
  - Done when: You can explain domain, forest and trust.
  - Links: [Microsoft: AD overview](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/virtual-dc/active-directory-domain-services-overview)
- [ ] **Day 177: AD, second pass** (Learn)
  - Do: Read three introductory articles on AD Security and add group policy to your drawing.
  - Done when: You can explain what a domain controller stores.
  - Links: [AD Security](https://adsecurity.org/)
- [ ] **Day 178: Kerberos** (Learn)
  - Do: Read the overview and draw the ticket exchange.
  - Done when: You can explain it as a cinema ticket story.
  - Links: [Microsoft: Kerberos](https://learn.microsoft.com/en-us/windows-server/security/kerberos/kerberos-authentication-overview)
- [ ] **Day 179: Common AD weaknesses** (Learn)
  - Do: Read Microsoft's list of ways attackers get in.
  - Done when: You listed the five that worry you most.
  - Links: [Microsoft: securing AD](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/best-practices-for-securing-active-directory)
- [ ] **Day 180: Week review** (Make)
  - Do: Write a two-page AD guide for a developer who has never seen it.
  - Done when: It includes both of your drawings.
  - Links: [AD Security](https://adsecurity.org/)
- **Week 36 quiz**
  1. What does a domain controller do? *Answer: It stores directory data and authenticates users and computers.*
  2. What does Kerberos avoid sending? *Answer: The user's password.*
  - Say aloud, as in an interview: Explain Kerberos in one minute.

#### Week 37: Identity attacks and their signals

- [ ] **Day 181: Password spraying** (Learn)
  - Do: Study the technique, how it is detected and how it is prevented.
  - Done when: You can explain why account lockout alone is not enough.
  - Links: [ATT&CK: Password spraying](https://attack.mitre.org/techniques/T1110/003/)
- [ ] **Day 182: Kerberoasting** (Learn)
  - Do: Study the technique page, focusing on detection and mitigation.
  - Done when: You can say which event shows it and which account setting prevents it.
  - Links: [ATT&CK: Kerberoasting](https://attack.mitre.org/techniques/T1558/003/)
- [ ] **Day 183: Credential theft** (Learn)
  - Do: Study the technique and the Windows features that limit it.
  - Done when: You can explain what Credential Guard protects.
  - Links: [ATT&CK: Credential dumping](https://attack.mitre.org/techniques/T1003/), [Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/)
- [ ] **Day 184: Lateral movement** (Learn)
  - Do: Study remote services and how normal admin work differs from abuse.
  - Done when: You listed three signs of abnormal logons.
  - Links: [ATT&CK: Remote services](https://attack.mitre.org/techniques/T1021/)
- [ ] **Day 185: Find it in logs** (Defend)
  - Do: Use public recorded datasets and find one identity attack in the events.
  - Done when: You have the exact events, with a timeline.
  - Links: [GitHub: Security-Datasets](https://github.com/OTRF/Security-Datasets)
- **Week 37 quiz**
  1. How does password spraying avoid lockouts? *Answer: It tries a few common passwords across many accounts.*
  2. How do you reduce Kerberoasting risk? *Answer: Managed service accounts or long random passwords, strong encryption types and few privileges.*
  - Say aloud, as in an interview: How would you detect a stolen account?

#### Week 38: Attack paths

- [ ] **Day 186: Thinking in graphs** (Learn)
  - Do: Read how BloodHound models permissions as paths.
  - Done when: You can explain why one group membership can matter so much.
  - Links: [BloodHound](https://bloodhound.specterops.io/get-started/quickstart/community-edition-quickstart)
- [ ] **Day 187: Explore sample data** (Defend)
  - Do: Load BloodHound's sample dataset and find the shortest path to the top group.
  - Done when: You can name the one edge to remove first.
  - Links: [GitHub: BloodHound](https://github.com/SpecterOps/BloodHound)
- [ ] **Day 188: Tiered administration** (Defend)
  - Do: Read Microsoft's privileged access model and design tiers for a small company.
  - Done when: Your design says which accounts may log in where.
  - Links: [Microsoft: access model](https://learn.microsoft.com/en-us/security/privileged-access-workstations/privileged-access-access-model)
- [ ] **Day 189: Zero trust** (Defend)
  - Do: Read sections 2 and 3 of NIST's zero trust paper.
  - Done when: You can explain it without using the word product.
  - Links: [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final)
- [ ] **Day 190: Week review: hardening plan** (Make)
  - Do: Write a prioritised 90-day AD hardening plan.
  - Done when: Ten actions, ordered by risk reduced per effort.
  - Links: [Microsoft: securing AD](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/best-practices-for-securing-active-directory)
- **Week 38 quiz**
  1. Why do graphs help in Active Directory? *Answer: Small permissions join into paths that lists do not show.*
  2. What is tiering? *Answer: Keeping powerful accounts away from less trusted machines.*
  - Say aloud, as in an interview: What does zero trust mean in practice?

#### Week 39: Email and endpoints

- [ ] **Day 191: Phishing analysis** (Defend)
  - Do: Do the PhishStrike lab.
  - Done when: The lab is complete and you wrote a user warning.
  - Links: [CyberDefenders: phishstrike](https://cyberdefenders.org/blueteam-ctf-challenges/phishstrike/)
- [ ] **Day 192: Email authentication** (Defend)
  - Do: Learn SPF, DKIM and DMARC, then read the records of three big companies.
  - Done when: You can say which of the three would reject a forged email.
  - Links: [DMARC overview](https://dmarc.org/overview/)
- [ ] **Day 193: A phishing kit from the inside** (Defend)
  - Do: Do the GrabThePhisher lab.
  - Done when: The lab is complete.
  - Links: [CyberDefenders: grabthephisher](https://cyberdefenders.org/blueteam-ctf-challenges/grabthephisher/)
- [ ] **Day 194: How endpoint tools see things** (Learn)
  - Do: Study command and scripting interpreters, the most reported technique.
  - Done when: You can explain why the parent process matters.
  - Links: [ATT&CK: Command interpreters](https://attack.mitre.org/techniques/T1059/), [Red Canary report](https://redcanary.com/threat-detection-report/)
- [ ] **Day 195: Endpoint queries** (Defend)
  - Do: Install osquery on your Mac and write five queries.
  - Done when: One query lists programs that start at login.
  - Links: [osquery](https://osquery.readthedocs.io/en/stable/)
- **Week 39 quiz**
  1. What does DMARC add to SPF and DKIM? *Answer: It ties them to the visible sender and says what to do on failure.*
  2. Why does the parent process matter? *Answer: A document program starting a shell is far more suspicious than an administrator starting one.*
  - Say aloud, as in an interview: A user reports a phishing email. Walk me through your steps.

#### Week 40: Persistence and command traffic

- [ ] **Day 196: Persistence** (Learn)
  - Do: Study the tactic and pick five common techniques.
  - Done when: You wrote where each leaves a trace.
  - Links: [Persistence tactic](https://attack.mitre.org/tactics/TA0003/)
- [ ] **Day 197: Command and control** (Learn)
  - Do: Study the tactic from the defender's side.
  - Done when: You can explain beaconing and why jitter makes it harder to see.
  - Links: [Command and control tactic](https://attack.mitre.org/tactics/TA0011/)
- [ ] **Day 198: Hunt for beacons** (Defend)
  - Do: Do one free threat hunting lab on network traffic.
  - Done when: You can explain which numbers gave it away.
  - Links: [Active Countermeasures labs](https://activecm.github.io/threat-hunting-labs/)
- [ ] **Day 199: Analyse malicious traffic** (Defend)
  - Do: Do one recorded traffic exercise in Wireshark. Do not open any extracted files.
  - Done when: You wrote the victim, time and indicators.
  - Links: [Traffic exercises](https://www.malware-traffic-analysis.net/training-exercises.html)
- [ ] **Day 200: Week review** (Make)
  - Do: Build a table of ten techniques with log source, signal and mitigation.
  - Done when: All ten rows are complete.
  - Links: [ATT&CK](https://attack.mitre.org/)
- **Week 40 quiz**
  1. What is beaconing? *Answer: Regular check-ins from an infected machine to its controller.*
  2. Why do attackers need persistence? *Answer: To keep access after a restart or a password change.*
  - Say aloud, as in an interview: How would you find malware that uses normal HTTPS?

#### Week 41: Known vulnerabilities

- [ ] **Day 201: From advisory to risk** (Learn)
  - Do: Pick one entry from CISA's list and read the vendor advisory and patch notes.
  - Done when: You can explain cause, impact and fix.
  - Links: [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [ ] **Day 202: One known flaw, locally** (Attack lab)
  - Do: Start one older web vulnerability from Vulhub on your Mac, with ports bound to localhost only.
  - Done when: You saw the effect and confirmed the patched version is safe.
  - Links: [GitHub: vulhub](https://github.com/vulhub/vulhub)
- [ ] **Day 203: Scan for it** (Defend)
  - Do: Use Trivy to find the same flaw in the image.
  - Done when: You can explain one false alarm.
  - Links: [GitHub: trivy](https://github.com/aquasecurity/trivy)
- [ ] **Day 204: Prioritise a list** (Defend)
  - Do: Take 30 scanner results and rank them by exposure, exploitation and impact.
  - Done when: Your top five has reasons a manager would accept.
  - Links: [EPSS](https://www.first.org/epss/)
- [ ] **Day 205: Write a patch policy** (Make)
  - Do: Define deadlines by risk, exceptions and how to verify a fix.
  - Done when: It fits on one page.
  - Links: [CIS Controls](https://www.cisecurity.org/controls)
- **Week 41 quiz**
  1. What does CISA's list tell you that CVSS does not? *Answer: That a vulnerability is really being exploited.*
  2. How do you verify a patch? *Answer: Check the version, rescan, and confirm that the flaw no longer works.*
  - Say aloud, as in an interview: A critical patch might break production. What do you do?

#### Week 42: Safe attack simulation

- [ ] **Day 206: Purple teaming** (Learn)
  - Do: Read how Atomic Red Team tests are built.
  - Done when: You can explain why tests should be small.
  - Links: [Atomic Red Team](https://www.atomicredteam.io/), [GitHub: atomic-red-team](https://github.com/redcanaryco/atomic-red-team)
- [ ] **Day 207: Test one technique** (Defend)
  - Do: Pick one harmless discovery test and run it in a disposable Linux container.
  - Done when: You have the test, the log and the clean-up step.
  - Links: [GitHub: atomic-red-team](https://github.com/redcanaryco/atomic-red-team)
- [ ] **Day 208: Automated emulation** (Learn)
  - Do: Read how Caldera and public emulation plans work.
  - Done when: You can compare a single test with a full plan.
  - Links: [Caldera](https://caldera.mitre.org/), [GitHub: adversary_emulation_library](https://github.com/center-for-threat-informed-defense/adversary_emulation_library)
- [ ] **Day 209: Study one threat group** (Defend)
  - Do: Read about one group, then choose the five behaviours most relevant to a bank.
  - Done when: Each has a planned detection.
  - Links: [APT29](https://attack.mitre.org/groups/G0016/)
- [ ] **Day 210: Plan a purple exercise** (Make)
  - Do: Write a half-day exercise: goals, safe tests, expected alerts and stop rules.
  - Done when: Someone else could run it.
  - Links: [ATT&CK resources](https://attack.mitre.org/resources/)
- **Week 42 quiz**
  1. What is purple teaming? *Answer: Attack and defence working together to test and improve detection.*
  2. Why use small tests? *Answer: They are safer, repeatable, and show exactly what was missed.*
  - Say aloud, as in an interview: How do you prove that a detection works?

#### Week 43: Project 4: attack-path report

- [ ] **Day 211: Design a fictional company** (Make)
  - Do: Draw 50 staff, an AD domain, a web shop, a VPN and a cloud account.
  - Done when: Your diagram shows every trust boundary.
  - Links: [OWASP: Threat Modeling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)
- [ ] **Day 212: Find the paths** (Make)
  - Do: Describe three realistic routes to its customer data, by ATT&CK technique only.
  - Done when: Every step has a technique ID.
  - Links: [ATT&CK](https://attack.mitre.org/)
- [ ] **Day 213: Break the paths** (Defend)
  - Do: Add one preventive and one detective control per step.
  - Done when: No path survives with all controls in place.
  - Links: [D3FEND](https://d3fend.mitre.org/)
- [ ] **Day 214: Write for two readers** (Make)
  - Do: Write one page for executives and four for engineers.
  - Done when: A friend outside tech understands page one.
  - Links: [Public reports](https://github.com/juliocesarfort/public-pentesting-reports)
- [ ] **Day 215: Get feedback** (Make)
  - Do: Ask one student, teacher or online peer to review it, and improve it.
  - Done when: You made at least three changes.
  - Links: [Notes repo](https://github.com/)
- **Week 43 quiz**
  1. What is a trust boundary? *Answer: A line where data or control moves between different levels of trust.*
  2. What should page one of a report contain? *Answer: The main risk, its business impact and what to do next.*
  - Say aloud, as in an interview: Explain a technical risk to a chief executive.

#### Week 44: Infrastructure checkpoint

- [ ] **Day 216: One room alone** (Attack lab)
  - Do: Do Expose without a walkthrough, for one session only.
  - Done when: You wrote where you got stuck and what you tried.
  - Links: [TryHackMe: Expose](https://tryhackme.com/room/expose)
- [ ] **Day 217: Red team basics for defenders** (Defend)
  - Do: Do the Red Team Fundamentals room.
  - Done when: You can explain red, blue and purple roles.
  - Links: [TryHackMe: Red Team Fundamentals](https://tryhackme.com/room/redteamfundamentals)
- [ ] **Day 218: Hunting a foothold** (Defend)
  - Do: Do the Threat Hunting: Foothold room.
  - Done when: You noted three hunting ideas to reuse.
  - Links: [TryHackMe: Hunting Foothold](https://tryhackme.com/room/threathuntingfoothold)
- [ ] **Day 219: Catch-up day** (Learn)
  - Do: Finish what is open.
  - Done when: Your open list is empty.
  - Links: [HTB Starting Point](https://app.hackthebox.com/starting-point)
- [ ] **Day 220: Checkpoint 4** (Make)
  - Do: Explain a complete intrusion aloud, and at each step say how you would see it and stop it.
  - Done when: You did it in ten minutes without notes.
  - Links: [ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/)
- **Week 44 quiz**
  1. How do preventive and detective controls differ? *Answer: One stops the action. The other tells you it happened.*
  2. Which steps does an intruder often repeat? *Answer: Discovery, credential access and lateral movement.*
  - Say aloud, as in an interview: Tell me about a time you changed your mind because of evidence.

### OSCP: Finding weak points

Work out what a target runs and where it is weak.

- [ ] **Information gathering.** The main plan only scans your own machine.
  - Lessons: [Network Enumeration with Nmap](https://academy.hackthebox.com/course/preview/network-enumeration-with-nmap), [Footprinting](https://academy.hackthebox.com/course/preview/footprinting)
  - Practice: [Passive Recon](https://tryhackme.com/room/passiverecon), [Active Recon](https://tryhackme.com/room/activerecon), [Nmap](https://tryhackme.com/room/nmap01)
  - References: [Nmap book](https://nmap.org/book/toc.html)
  - Terms:
    - **Enumeration:** Listing everything a target shows: services, versions, users and shared folders. It is where most of your exam time goes.
    - **Passive and active:** Passive means using public sources without touching the target. Active means contacting it directly, so it can be logged.
    - **Attack surface:** Every place where someone could try to get in. Less of it means less to defend.
- [ ] **Vulnerability scanning.** The main plan only scans a container image.
  - Lessons: [Vulnerability Assessment](https://academy.hackthebox.com/course/preview/vulnerability-assessment)
  - Practice: [OpenVAS](https://tryhackme.com/room/openvas)
  - References: [National Vulnerability Database](https://nvd.nist.gov/vuln)
  - Terms:
    - **CVE:** The public ID number of one known flaw, such as CVE-2021-44228.
    - **CVSS:** A score from 0 to 10 for how severe a flaw is. It does not say how risky it is for your company.
    - **False positive:** An alarm about a problem that is not there. This is why every scanner result is checked by hand.
- [ ] **Known applications.** Practise recognising common software and its known weaknesses.
  - Lessons: [Attacking Common Applications](https://academy.hackthebox.com/course/preview/attacking-common-applications)
  - Terms:
    - **Default credentials:** The username and password a product ships with. They should be changed on day one.
    - **Content management system:** Software for running a website, such as WordPress. Old plugins are a common weak point.

### OSCP: One machine

Go from a normal user to full control of one machine.

- [ ] **Password attacks.** Theory only in the main plan.
  - Lessons: [Password Attacks](https://academy.hackthebox.com/course/preview/password-attacks)
  - Practice: [Crack the Hash](https://tryhackme.com/room/crackthehash), [Hydra](https://tryhackme.com/room/hydra)
  - References: [ATT&CK brute force](https://attack.mitre.org/techniques/T1110/)
  - Terms:
    - **Hash:** A one-way fingerprint of a password. Systems store this instead of the password.
    - **Salt:** Random data added before hashing, so two people with the same password get different hashes.
    - **Brute force:** Trying every possible password. Long passwords make this impractical.
    - **Dictionary attack:** Trying a list of likely passwords. Unique, random passwords defeat it.
    - **Password spraying:** Trying one common password on many accounts, to avoid locking any of them.
- [ ] **Linux privilege escalation.** Only one day in the main plan.
  - Lessons: [Linux Privilege Escalation](https://academy.hackthebox.com/course/preview/linux-privilege-escalation)
  - Practice: [Linux Privilege Escalation room](https://tryhackme.com/room/linprivesc), [Linux PrivEsc](https://tryhackme.com/room/linuxprivesc)
  - References: [ATT&CK privilege escalation](https://attack.mitre.org/tactics/TA0004/)
  - Terms:
    - **Privilege escalation:** Going from a normal user to a more powerful one. Think of a hotel guest who ends up with the master key.
    - **Root:** The Linux account that can do anything on the machine.
    - **SUID:** A file setting that makes a program run with its owner's rights instead of yours. Set on the wrong program, it is a risk.
    - **Misconfiguration:** A mistake in settings, not in code. It is fixed by changing the setting, not by installing a patch.
- [ ] **Windows privilege escalation.** Not in the main plan.
  - Lessons: [Windows Privilege Escalation](https://academy.hackthebox.com/course/preview/windows-privilege-escalation)
  - Practice: [Windows PrivEsc](https://tryhackme.com/room/windows10privesc)
  - Terms:
    - **SYSTEM:** The most powerful local account on Windows, used by the operating system itself.
    - **Service account:** An account that a program uses to run in the background. It should have only the rights that program needs.
    - **Access token:** The badge Windows gives a running program. It says who the program acts for and what it may do.
    - **UAC:** The Windows prompt that asks before a program gets administrator rights.
- [ ] **The Metasploit Framework.** In the exam you may use it on one target only.
  - Lessons: [Using the Metasploit Framework](https://academy.hackthebox.com/course/preview/using-the-metasploit-framework), [Metasploit Unleashed](https://www.offsec.com/metasploit-unleashed/)
  - References: [Metasploit documentation](https://docs.metasploit.com/)
  - Terms:
    - **Exploit:** Something that takes advantage of a flaw. The flaw is the weak lock, the exploit is the way through it.
    - **Payload:** What runs after an exploit works. The exploit opens the door, the payload is what goes in.
    - **Module:** One ready-made part of Metasploit, such as a scanner or an exploit.

## Level 3: Advanced

Test whole networks, catch attackers, secure the cloud and find new kinds of flaws.

### OSCP: A whole network

Move between machines and understand a Windows domain.

- [ ] **Active Directory.** Covers three syllabus topics: enumeration, authentication and lateral movement.
  - Lessons: [Active Directory Enumeration and Attacks](https://academy.hackthebox.com/course/preview/active-directory-enumeration--attacks), [TCM free video courses](https://academy.tcm-sec.com/p/learn-penetration-testing-free)
  - Practice: [Attacktive Directory](https://tryhackme.com/room/attacktivedirectory)
  - References: [ATT&CK Kerberos tickets](https://attack.mitre.org/techniques/T1558/), [ATT&CK lateral movement](https://attack.mitre.org/tactics/TA0008/), [OffSec AD exam preparation](https://help.offsec.com/hc/en-us/articles/4547917816468-OffSec-OSCP-Exam-with-AD-Preparation)
  - Terms:
    - **Domain:** A group of Windows computers and users managed from one place, like one school with one office.
    - **Domain controller:** The server that checks every login in the domain. If it falls, everything falls.
    - **Kerberos:** The login system that gives you tickets, so you do not send your password to every service.
    - **NTLM:** An older Windows login method. It is weaker than Kerberos, so companies try to retire it.
    - **Kerberoasting:** Requesting a service's ticket and guessing its password offline. Long, managed service passwords stop it.
    - **Lateral movement:** Moving from one computer to another inside a network, like going room to room after entering a building.
    - **Assumed breach:** A test that starts with a normal user's login already given. The OSCP Active Directory set works this way.
- [ ] **Tunnelling and pivoting.** Not in the main plan. Not confirmed that the Wreath room is still free.
  - Lessons: [Pivoting, Tunneling and Port Forwarding](https://academy.hackthebox.com/course/preview/pivoting-tunneling-and-port-forwarding)
  - Practice: [Wreath](https://tryhackme.com/room/wreath)
  - References: [ATT&CK tunnelling](https://attack.mitre.org/techniques/T1572/), [ATT&CK proxy](https://attack.mitre.org/techniques/T1090/)
  - Terms:
    - **Pivot:** Using one machine you can reach to talk to another that you cannot reach directly.
    - **Tunnel:** Carrying one kind of network traffic inside another, like a letter inside a second envelope.
    - **Port forwarding:** Sending traffic that arrives at one port on to a different machine or port.
    - **Segmentation:** Splitting a network into separate zones. It is the main defence against pivoting.
- [ ] **Client-side attacks, antivirus evasion, and exploit modification.** The main 390-day curriculum does not provide a complete practical course for these topics. The dedicated OSCP completion track below adds structured exercises and identifies where official OffSec lab access may still be needed.
  - References: [ATT&CK user execution](https://attack.mitre.org/techniques/T1204/), [ATT&CK obfuscated files](https://attack.mitre.org/techniques/T1027/), [Exploit Database manual](https://www.exploit-db.com/searchsploit), [PEN-200 syllabus](https://manage.offsec.com/app/uploads/2026/03/PEN-200_Syllabus.pdf)
  - Terms:
    - **Client-side attack:** An attack that targets a person's own program, such as a browser or document viewer, instead of a server.
    - **Signature:** A known pattern that antivirus looks for. It misses things it has never seen.
    - **Behaviour detection:** Watching what a program does instead of what it looks like. It covers what signatures miss.
    - **Proof of concept:** Code published to show that a flaw is real. Read it fully before you trust it, because some copies are fake or harmful.

### Phase 5: Detection and response

Find attackers in data, prove it and stop them.

**You finish with:** A tested detection rule set and a written incident investigation.

**Optional weekend challenge:** [Play a KC7 daily game or a short case](https://kc7cyber.com/modules)

#### Week 45: Log analysis with KQL

- [ ] **Day 221: KQL basics** (Learn)
  - Do: Do the common operators tutorial.
  - Done when: You can use where, summarize and project.
  - Links: [KQL tutorial](https://learn.microsoft.com/en-us/kusto/query/tutorials/learn-common-operators)
- [ ] **Day 222: First investigation** (Defend)
  - Do: Play the first recommended KC7 game.
  - Done when: You answered at least ten questions.
  - Links: [KC7 games](https://kc7cyber.com/modules)
- [ ] **Day 223: Finish the case** (Defend)
  - Do: Complete that game and write a timeline.
  - Done when: The timeline names the first compromised user.
  - Links: [KC7 games](https://kc7cyber.com/modules)
- [ ] **Day 224: A second case** (Defend)
  - Do: Start another KC7 game and note each query you reuse.
  - Done when: You saved five reusable queries.
  - Links: [KC7 games](https://kc7cyber.com/modules)
- [ ] **Day 225: Week review: query library** (Make)
  - Do: Clean your queries and explain each in one line.
  - Done when: Ten queries are in Git.
  - Links: [KQL tutorial](https://learn.microsoft.com/en-us/kusto/query/tutorials/learn-common-operators)
- **Week 45 quiz**
  1. What does summarize do in KQL? *Answer: It groups rows and calculates values such as counts.*
  2. Why filter by time first? *Answer: It makes the query faster and keeps the investigation focused.*
  - Say aloud, as in an interview: How do you start when all you have is one alert?

#### Week 46: Log analysis with Splunk

- [ ] **Day 226: Splunk search** (Learn)
  - Do: Learn search, stats and timechart from the official tutorial.
  - Done when: You can count events by field over time.
  - Links: [Splunk search tutorial](https://help.splunk.com/en/splunk-enterprise/get-started/search-tutorial)
- [ ] **Day 227: Boss of the SOC, part 1** (Defend)
  - Do: Make a free account and open the first available event.
  - Done when: You solved five questions.
  - Links: [Boss of the SOC](https://bots.splunk.com/)
- [ ] **Day 228: Boss of the SOC, part 2** (Defend)
  - Do: Continue the web attack scenario.
  - Done when: Ten are solved, with the search for each.
  - Links: [Boss of the SOC](https://bots.splunk.com/)
- [ ] **Day 229: Boss of the SOC, part 3** (Defend)
  - Do: Continue with the ransomware scenario.
  - Done when: You can describe the attack in five sentences.
  - Links: [Boss of the SOC](https://bots.splunk.com/), [GitHub: botsv1](https://github.com/splunk/botsv1)
- [ ] **Day 230: Week review** (Make)
  - Do: Translate three of your KQL queries to Splunk.
  - Done when: All three give the same kind of answer.
  - Links: [Splunk detections](https://research.splunk.com/)
- **Week 46 quiz**
  1. What does stats do in Splunk? *Answer: It calculates values such as counts, grouped by fields.*
  2. Why build a timeline? *Answer: It shows the order of events, the gaps and the likely cause.*
  - Say aloud, as in an interview: Tell me about an investigation, from the first clue to the conclusion.

#### Week 47: Detection rules with Sigma

- [ ] **Day 231: Sigma basics** (Learn)
  - Do: Read how rules are built.
  - Done when: You can explain selection, filter and condition.
  - Links: [Sigma rules](https://sigmahq.io/docs/basics/rules.html)
- [ ] **Day 232: Read good rules** (Defend)
  - Do: Study five public rules and note how each avoids false alarms.
  - Done when: You explained every filter in one of them.
  - Links: [GitHub: sigma](https://github.com/SigmaHQ/sigma)
- [ ] **Day 233: Write your first rule** (Defend)
  - Do: Detect one behaviour from the public event samples.
  - Done when: It matches the bad sample.
  - Links: [GitHub: EVTX-ATTACK-SAMPLES](https://github.com/sbousseaden/EVTX-ATTACK-SAMPLES), [Sigma guide](https://sigmahq.io/docs/guide/getting-started.html)
- [ ] **Day 234: Convert and run it** (Defend)
  - Do: Convert your rule to Splunk and KQL, and run it on samples with Chainsaw.
  - Done when: It produces the expected match.
  - Links: [Sigma converter](https://sigconverter.io/), [GitHub: chainsaw](https://github.com/WithSecureOpenSource/chainsaw)
- [ ] **Day 235: Document it** (Make)
  - Do: Describe the rule with goal, blind spots, false alarms and response steps.
  - Done when: Another analyst could act on the alert.
  - Links: [GitHub: alerting-detection-strategy-framework](https://github.com/palantir/alerting-detection-strategy-framework)
- **Week 47 quiz**
  1. What does condition do in a Sigma rule? *Answer: It says how the selections and filters combine.*
  2. What is a false positive? *Answer: An alert on harmless activity.*
  - Say aloud, as in an interview: How would you reduce noise without missing attacks?

#### Week 48: Detection engineering

- [ ] **Day 236: What makes a detection strong** (Learn)
  - Do: Read about the Pyramid of Pain and rank your own rules on it.
  - Done when: You can explain why hashes are weak.
  - Links: [Pyramid of Pain](https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html)
- [ ] **Day 237: Detection as code** (Defend)
  - Do: Put your rules in Git with a test for each: one bad and one normal sample.
  - Done when: Tests run with one command.
  - Links: [pytest](https://docs.pytest.org/en/stable/getting-started.html)
- [ ] **Day 238: Automate it** (Defend)
  - Do: Run those tests on every push with GitHub Actions.
  - Done when: A broken rule blocks the merge.
  - Links: [GitHub Actions](https://docs.github.com/en/actions/get-started/quickstart)
- [ ] **Day 239: Compare with professionals** (Defend)
  - Do: Read three Elastic rules and improve one of yours with what you learn.
  - Done when: The change is explained in your commit.
  - Links: [GitHub: detection-rules](https://github.com/elastic/detection-rules)
- [ ] **Day 240: Coverage map** (Make)
  - Do: Map your rules to ATT&CK and choose the next three gaps by risk.
  - Done when: You can defend why those three come first.
  - Links: [ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/)
- **Week 48 quiz**
  1. What is at the top of the Pyramid of Pain? *Answer: Tactics, techniques and procedures, because they are hardest to change.*
  2. Why keep detections in Git? *Answer: History, review, tests and easy rollback.*
  - Say aloud, as in an interview: How do you decide which detection to build next?

#### Week 49: Network detection

- [ ] **Day 241: Zeek logs** (Learn)
  - Do: Learn what the connection, DNS and HTTP logs hold.
  - Done when: You can explain ten fields.
  - Links: [Zeek logs](https://docs.zeek.org/en/current/reference/logs/index.html)
- [ ] **Day 242: Use Zeek** (Defend)
  - Do: Turn one exercise capture into Zeek logs in a container and find the odd traffic.
  - Done when: You found it from logs alone.
  - Links: [GitHub: zeek](https://github.com/zeek/zeek), [Traffic exercises](https://www.malware-traffic-analysis.net/training-exercises.html)
- [ ] **Day 243: Suricata rules** (Learn)
  - Do: Learn the parts of a rule.
  - Done when: You can read a public rule aloud.
  - Links: [Suricata rules](https://docs.suricata.io/en/latest/rules/intro.html)
- [ ] **Day 244: Write network rules** (Defend)
  - Do: Write two rules and test them on a capture.
  - Done when: Each matches only what it should.
  - Links: [Suricata rules](https://docs.suricata.io/en/latest/rules/intro.html)
- [ ] **Day 245: Network lab** (Defend)
  - Do: Do the XLMRat lab.
  - Done when: The lab is complete.
  - Links: [CyberDefenders: xlmrat](https://cyberdefenders.org/blueteam-ctf-challenges/xlmrat/)
- **Week 49 quiz**
  1. How does Zeek differ from Suricata in common use? *Answer: Zeek describes activity in rich logs. Suricata mainly alerts on rules.*
  2. What can you learn from encrypted traffic? *Answer: Who talked to whom, when, how much, and some handshake details.*
  - Say aloud, as in an interview: How would you spot data leaving the network?

#### Week 50: Incident response

- [ ] **Day 246: How incidents are handled** (Learn)
  - Do: Read NIST's current incident response guidance.
  - Done when: You can map it to the six CSF functions.
  - Links: [NIST SP 800-61r3](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [ ] **Day 247: Running an incident** (Learn)
  - Do: Read Google's chapter on incident response.
  - Done when: You can explain the incident commander role.
  - Links: [Google SRE: incidents](https://sre.google/workbook/incident-response/)
- [ ] **Day 248: Write a playbook** (Defend)
  - Do: Write one for a stolen account: detect, contain, recover, learn.
  - Done when: Each step has an owner and a decision point.
  - Links: [CISA playbooks](https://www.cisa.gov/resources-tools/resources/federal-government-cybersecurity-incident-and-vulnerability-response-playbooks)
- [ ] **Day 249: Tabletop exercise** (Defend)
  - Do: Run a CISA scenario with one friend.
  - Done when: You wrote down three gaps you discovered.
  - Links: [CISA tabletop packages](https://www.cisa.gov/resources-tools/services/cisa-tabletop-exercise-packages)
- [ ] **Day 250: Week review: blameless report** (Make)
  - Do: Write a post-incident review for the KC7 or Splunk case.
  - Done when: It blames systems, not people, and has five actions.
  - Links: [Google SRE: postmortems](https://sre.google/sre-book/postmortem-culture/)
- **Week 50 quiz**
  1. What does an incident commander do? *Answer: Coordinates people and decisions, and does not do every technical fix.*
  2. Why hold a blameless review? *Answer: People share the truth, so the real cause can be fixed.*
  - Say aloud, as in an interview: You find ransomware at 2 a.m. What are your first five actions?

#### Week 51: Memory forensics

- [ ] **Day 251: What memory can show** (Learn)
  - Do: Read the Volatility basics.
  - Done when: You can explain why memory is collected before shutdown.
  - Links: [Volatility 3](https://volatility3.readthedocs.io/en/latest/)
- [ ] **Day 252: Lab: Reveal** (Defend)
  - Do: Do the lab using Volatility.
  - Done when: The lab is complete.
  - Links: [CyberDefenders: reveal](https://cyberdefenders.org/blueteam-ctf-challenges/reveal/)
- [ ] **Day 253: Lab: Ramnit** (Defend)
  - Do: Do the lab with fewer hints.
  - Done when: The lab is complete.
  - Links: [CyberDefenders: ramnit](https://cyberdefenders.org/blueteam-ctf-challenges/ramnit/)
- [ ] **Day 254: Lab: RedLine** (Defend)
  - Do: Do the lab and write a timeline.
  - Done when: Your timeline has at least six events.
  - Links: [CyberDefenders: redline](https://cyberdefenders.org/blueteam-ctf-challenges/redline/)
- [ ] **Day 255: Week review** (Make)
  - Do: Write your own memory analysis checklist.
  - Done when: It fits on one page and you used it once.
  - Links: [Hunt Evil poster](https://www.sans.org/posters/hunt-evil/)
- **Week 51 quiz**
  1. Why collect memory before shutdown? *Answer: Its contents are lost when the power goes off.*
  2. Name two things memory can reveal. *Answer: Running processes and network connections.*
  - Say aloud, as in an interview: When should you isolate a machine instead of turning it off?

#### Week 52: Disk and Linux forensics

- [ ] **Day 256: Windows evidence** (Learn)
  - Do: Learn which common artefacts show that a program ran.
  - Done when: You can name four and what each proves.
  - Links: [Zimmerman tools](https://ericzimmerman.github.io/)
- [ ] **Day 257: Lab: Insider** (Defend)
  - Do: Investigate a Linux disk.
  - Done when: The lab is complete.
  - Links: [CyberDefenders: insider](https://cyberdefenders.org/blueteam-ctf-challenges/insider/)
- [ ] **Day 258: Linux processes** (Defend)
  - Do: Do the Linux Process Analysis room.
  - Done when: You noted five commands for live response.
  - Links: [TryHackMe: Linux processes](https://tryhackme.com/room/linuxprocessanalysis)
- [ ] **Day 259: A full case, part 1** (Defend)
  - Do: Start the Stolen Szechuan Sauce case. Check download sizes first and use only what fits your disk.
  - Done when: You have evidence notes and hashes.
  - Links: [Case 001](https://dfirmadness.com/the-stolen-szechuan-sauce/)
- [ ] **Day 260: A full case, part 2** (Defend)
  - Do: Answer as many case questions as your evidence allows.
  - Done when: Every answer cites its evidence.
  - Links: [Case 001](https://dfirmadness.com/the-stolen-szechuan-sauce/)
- **Week 52 quiz**
  1. Why hash evidence? *Answer: To show that it has not changed.*
  2. Does a program on disk prove that it ran? *Answer: No. You need execution evidence.*
  - Say aloud, as in an interview: How do you keep evidence trustworthy?

#### Week 53: Ransomware and server attacks

- [ ] **Day 261: Lab: BlueSky, part 1** (Defend)
  - Do: Start the ransomware lab.
  - Done when: You found how the attacker got in.
  - Links: [CyberDefenders: bluesky ransomware](https://cyberdefenders.org/blueteam-ctf-challenges/bluesky-ransomware/)
- [ ] **Day 262: Lab: BlueSky, part 2** (Defend)
  - Do: Finish it and map it to ATT&CK.
  - Done when: The lab is complete.
  - Links: [CyberDefenders: bluesky ransomware](https://cyberdefenders.org/blueteam-ctf-challenges/bluesky-ransomware/)
- [ ] **Day 263: Lab: OpenWire** (Defend)
  - Do: Investigate an attack on a message server.
  - Done when: The lab is complete.
  - Links: [CyberDefenders: openwire](https://cyberdefenders.org/blueteam-ctf-challenges/openwire/)
- [ ] **Day 264: Ransomware readiness** (Defend)
  - Do: Read CISA's guide and score a fictional company.
  - Done when: You listed its five biggest gaps.
  - Links: [CISA: StopRansomware](https://www.cisa.gov/stopransomware/ransomware-guide)
- [ ] **Day 265: Recovery plan** (Make)
  - Do: Write a backup and restore plan, then really restore one of your own backups.
  - Done when: A restored file opens correctly.
  - Links: [CISA: StopRansomware](https://www.cisa.gov/stopransomware/ransomware-guide)
- **Week 53 quiz**
  1. What makes a backup useful against ransomware? *Answer: It is offline or cannot be changed, and restoring it has been tested.*
  2. Why find the first entry point? *Answer: Otherwise the attacker can return the same way.*
  - Say aloud, as in an interview: Should a company pay a ransom? How would you advise it?

#### Week 54: Malware analysis for responders

- [ ] **Day 266: Lab: Tusk Infostealer** (Defend)
  - Do: Do the lab.
  - Done when: The lab is complete.
  - Links: [CyberDefenders: tusk infostealer](https://cyberdefenders.org/blueteam-ctf-challenges/tusk-infostealer/)
- [ ] **Day 267: Lab: XWorm, part 1** (Defend)
  - Do: Start the lab, using only its provided environment or online reports.
  - Done when: You listed its behaviours.
  - Links: [CyberDefenders: xworm](https://cyberdefenders.org/blueteam-ctf-challenges/xworm/)
- [ ] **Day 268: Lab: XWorm, part 2** (Defend)
  - Do: Finish the lab.
  - Done when: The lab is complete.
  - Links: [CyberDefenders: xworm](https://cyberdefenders.org/blueteam-ctf-challenges/xworm/)
- [ ] **Day 269: From report to rule** (Defend)
  - Do: Write one Sigma and one YARA rule from a public report.
  - Done when: Both have a normal sample they do not match.
  - Links: [DFIR Report](https://thedfirreport.com/)
- [ ] **Day 270: Write an intel summary** (Make)
  - Do: Summarise one malware family for a security team in one page.
  - Done when: It ends with actions, not only facts.
  - Links: [MalwareBazaar](https://bazaar.abuse.ch/)
- **Week 54 quiz**
  1. What is an indicator of compromise? *Answer: Evidence such as a hash, domain or file name that suggests an intrusion.*
  2. What makes intelligence actionable? *Answer: Someone can decide or do something because of it.*
  - Say aloud, as in an interview: How would you use a public threat report in your team?

#### Week 55: Threat hunting

- [ ] **Day 271: Hunting method** (Learn)
  - Do: Read the Threat Hunter Playbook introduction and learn to start from a hypothesis.
  - Done when: You wrote three testable hypotheses.
  - Links: [Threat Hunter Playbook](https://threathunterplaybook.com/)
- [ ] **Day 272: Hunt 1** (Defend)
  - Do: Test one hypothesis on a public dataset.
  - Done when: You wrote the result, even if you found nothing.
  - Links: [GitHub: Security-Datasets](https://github.com/OTRF/Security-Datasets)
- [ ] **Day 273: Hunt 2** (Defend)
  - Do: Use counting and rarity to find unusual processes.
  - Done when: You can explain why rare is not the same as bad.
  - Links: [GitHub: Security-Datasets](https://github.com/OTRF/Security-Datasets)
- [ ] **Day 274: Collecting at scale** (Learn)
  - Do: Read how Velociraptor gathers evidence from many machines.
  - Done when: You can explain what an artifact is there.
  - Links: [Velociraptor](https://docs.velociraptor.app/)
- [ ] **Day 275: Turn a hunt into a rule** (Make)
  - Do: Convert your best hunt into a tested detection.
  - Done when: It is in your rule repo and passes tests.
  - Links: [GitHub: sigma](https://github.com/SigmaHQ/sigma)
- **Week 55 quiz**
  1. How does hunting differ from alerting? *Answer: Hunting is people testing an idea. Alerting is automatic.*
  2. Is a hunt that finds nothing a failure? *Answer: No. It can confirm coverage or reveal missing data.*
  - Say aloud, as in an interview: Give me a hunting hypothesis and how you would test it.

#### Week 56: Automation and AI in the SOC

- [ ] **Day 276: Alert enrichment** (Make)
  - Do: Write a Python tool that adds context to an alert from local files or a free API.
  - Done when: It handles a failed lookup without crashing.
  - Links: [abuse.ch URLhaus](https://urlhaus.abuse.ch/)
- [ ] **Day 277: Safe automation** (Make)
  - Do: Add a human approval step and an audit log before any action.
  - Done when: No action can happen without a name attached.
  - Links: [OWASP: Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [ ] **Day 278: Threats to AI systems** (Learn)
  - Do: Read the OWASP list for LLM applications.
  - Done when: You can explain prompt injection and excessive agency.
  - Links: [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/)
- [ ] **Day 279: LLM attack labs** (Attack lab)
  - Do: Do two labs on LLMs with access to tools.
  - Done when: Both are solved and you wrote the design fix.
  - Links: [Read: Exploiting LLM APIs, functions, and plugins](https://portswigger.net/web-security/llm-attacks#B39F3842C1E9DFA8181047CD685D6B2C), [Lab: exploiting llm apis with excessive agency](https://portswigger.net/web-security/llm-attacks/lab-exploiting-llm-apis-with-excessive-agency), [Lab: exploiting vulnerabilities in llm apis](https://portswigger.net/web-security/llm-attacks/lab-exploiting-vulnerabilities-in-llm-apis)
- [ ] **Day 280: Design a safe triage agent** (Defend)
  - Do: Write a design for an AI helper that reads untrusted logs with minimal permissions.
  - Done when: The design survives a log line that contains instructions.
  - Links: [OWASP: LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- **Week 56 quiz**
  1. What is indirect prompt injection? *Answer: Instructions hidden in content that the model reads.*
  2. Why keep a human approval step? *Answer: Automation can be wrong or tricked, and some actions are hard to undo.*
  - Say aloud, as in an interview: What would you automate in a security team, and what would you never automate?

#### Week 57: Project 5: detection lab

- [ ] **Day 281: Choose five threats** (Make)
  - Do: Pick five techniques that matter to a small company, with reasons.
  - Done when: Each has a data source you really have.
  - Links: [ATT&CK](https://attack.mitre.org/)
- [ ] **Day 282: Build rules 1 to 3** (Defend)
  - Do: Write, test and document three rules.
  - Done when: All tests pass.
  - Links: [GitHub: sigma](https://github.com/SigmaHQ/sigma)
- [ ] **Day 283: Build rules 4 and 5** (Defend)
  - Do: Write two behaviour-based rules.
  - Done when: They still work when names and hashes change.
  - Links: [GitHub: Security-Datasets](https://github.com/OTRF/Security-Datasets)
- [ ] **Day 284: Measure them** (Defend)
  - Do: Report precision on normal data and tune the noisiest rule.
  - Done when: You show numbers before and after.
  - Links: [GitHub: detection-rules](https://github.com/elastic/detection-rules)
- [ ] **Day 285: Publish** (Make)
  - Do: Write a README with coverage, limits and test results.
  - Done when: The repo is public and the tests are green.
  - Links: [GitHub Actions](https://docs.github.com/en/actions/get-started/quickstart)
- **Week 57 quiz**
  1. What does precision measure? *Answer: The share of alerts that are truly bad.*
  2. Why test on normal data? *Answer: To see how noisy a rule will be in real life.*
  - Say aloud, as in an interview: Show me a detection you built. What are its blind spots?

#### Week 58: Detection checkpoint

- [ ] **Day 286: Timed investigation** (Defend)
  - Do: Play a new, harder KC7 game with a 60-minute limit.
  - Done when: You produced a timeline within the hour.
  - Links: [KC7 games](https://kc7cyber.com/modules)
- [ ] **Day 287: Finish and brief** (Defend)
  - Do: Finish the case and record a five-minute spoken briefing.
  - Done when: A non-technical friend understood it.
  - Links: [KC7 games](https://kc7cyber.com/modules)
- [ ] **Day 288: Contribute** (Defend)
  - Do: Improve a public Sigma rule or its documentation and open a pull request.
  - Done when: The pull request is open.
  - Links: [GitHub: sigma](https://github.com/SigmaHQ/sigma)
- [ ] **Day 289: Catch-up day** (Learn)
  - Do: Finish what is open.
  - Done when: Your open list is empty.
  - Links: [Splunk detections](https://research.splunk.com/)
- [ ] **Day 290: Checkpoint 5** (Make)
  - Do: For ten techniques, state the data source, the rule idea, a false alarm and the first response step.
  - Done when: You did all ten without notes.
  - Links: [ATT&CK](https://attack.mitre.org/)
- **Week 58 quiz**
  1. What should a good handover include? *Answer: What is known, what is not, what was done and what comes next.*
  2. What is dwell time? *Answer: How long an attacker stays before being found.*
  - Say aloud, as in an interview: Brief me on an incident in two minutes.

### Phase 6: Cloud, containers and pipelines

Secure how modern companies build and run software.

**You finish with:** A hardened deployment with a secure build pipeline.

**Optional weekend challenge:** [Try one lab from the cloud labs list](https://github.com/iknowjason/Awesome-CloudSec-Labs)

#### Week 59: Cloud identity

- [ ] **Day 291: Cloud basics** (Learn)
  - Do: Read AWS's introduction to IAM and the shared responsibility model.
  - Done when: You can say what the customer must always secure.
  - Links: [AWS IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html), [Shared responsibility](https://aws.amazon.com/compliance/shared-responsibility-model/)
- [ ] **Day 292: How permissions are decided** (Learn)
  - Do: Read the policy evaluation logic and draw it.
  - Done when: You can explain why an explicit deny wins.
  - Links: [AWS policy logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)
- [ ] **Day 293: flaws.cloud, part 1** (Attack lab)
  - Do: Do levels 1 to 3. No AWS account of your own is needed at the start.
  - Done when: You wrote the root cause of each.
  - Links: [flaws.cloud](http://flaws.cloud/)
- [ ] **Day 294: flaws.cloud, part 2** (Attack lab)
  - Do: Do levels 4 to 6.
  - Done when: You can explain why the metadata service matters.
  - Links: [flaws.cloud](http://flaws.cloud/)
- [ ] **Day 295: Fix what you found** (Defend)
  - Do: Write the correct policy or setting for each level.
  - Done when: Every level has a one-line prevention.
  - Links: [AWS security pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html)
- **Week 59 quiz**
  1. One policy allows an action and another denies it. What happens? *Answer: It is denied. An explicit deny always wins.*
  2. Who secures the data in cloud storage? *Answer: The customer, by choosing the settings and access.*
  - Say aloud, as in an interview: What are the most common causes of cloud breaches?

#### Week 60: Cloud attack and defence

- [ ] **Day 296: flaws2: defender path** (Defend)
  - Do: Do the defender path, which uses real logs.
  - Done when: You traced the attack through CloudTrail.
  - Links: [flaws2.cloud](http://flaws2.cloud/)
- [ ] **Day 297: flaws2: attacker path** (Attack lab)
  - Do: Do the attacker path and compare both sides.
  - Done when: You matched each action to its log.
  - Links: [flaws2.cloud](http://flaws2.cloud/)
- [ ] **Day 298: The Big IAM Challenge** (Attack lab)
  - Do: Solve as many of its levels as you can, in the browser.
  - Done when: You can explain each bad policy you met.
  - Links: [The Big IAM Challenge](https://bigiamchallenge.com/), [Read: policy conditions](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition.html)
- [ ] **Day 299: Open an AWS account safely** (Make)
  - Do: Choose the free plan, which lasts up to six months and may ask for a payment card. Turn on MFA for root and create a budget alert before anything else. No card? Do the same week on paper with the policy documents.
  - Done when: MFA is on, the budget alert exists and you have no root access keys.
  - Links: [AWS Free Tier](https://aws.amazon.com/free/), [Turn on MFA for root](https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-mfa-for-root.html), [Create a budget](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-create.html)
- [ ] **Day 300: Build a least-privilege role** (Defend)
  - Do: Create a private bucket and a role that can only read one folder in it. Delete both when you finish.
  - Done when: The allowed read works and two other calls are denied.
  - Links: [Grant least privilege](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html), [Test a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_testing-policies.html), [Block public access](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)
- **Week 60 quiz**
  1. Why prefer roles to long-term access keys? *Answer: Roles give short-lived credentials, so less can be leaked.*
  2. What two things protect a new AWS account first? *Answer: MFA on the root user and a budget alert.*
  - Say aloud, as in an interview: Write a least-privilege policy for one app. How do you test it?

#### Week 61: Cloud detection

- [ ] **Day 301: CloudTrail** (Defend)
  - Do: Learn what an event contains, then find your own actions from last week in the free event history.
  - Done when: You can say who, what, when and from where for one of your own events.
  - Links: [Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html), [Read: event fields](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html)
- [ ] **Day 302: Cloud techniques** (Learn)
  - Do: Study the cloud ATT&CK matrix.
  - Done when: You chose the five most relevant for a web company.
  - Links: [ATT&CK Cloud](https://attack.mitre.org/matrices/enterprise/cloud/)
- [ ] **Day 303: Read managed detections** (Defend)
  - Do: Study GuardDuty finding types and pick five.
  - Done when: You wrote a first response for each.
  - Links: [GuardDuty findings](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_finding-types-active.html)
- [ ] **Day 304: Write cloud rules** (Defend)
  - Do: Write two Sigma rules for CloudTrail with sample events.
  - Done when: Both pass your tests.
  - Links: [GitHub: sigma](https://github.com/SigmaHQ/sigma)
- [ ] **Day 305: Leaked key playbook** (Make)
  - Do: Write what to do in the first hour after a cloud key leaks.
  - Done when: Containment comes before investigation, with commands you can explain.
  - Links: [OWASP: Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Week 61 quiz**
  1. What does CloudTrail record? *Answer: API activity: who did what, when and from where.*
  2. What comes first after a key leaks? *Answer: Disable it, then check how it was used.*
  - Say aloud, as in an interview: A cloud key was pushed to a public repo. What do you do?

#### Week 62: Infrastructure as code

- [ ] **Day 306: Terraform basics** (Make)
  - Do: Create one small free-plan resource from code, change it, then destroy it.
  - Done when: You can explain plan, apply and state, and nothing is left running.
  - Links: [Create infrastructure](https://developer.hashicorp.com/terraform/tutorials/aws-get-started/aws-create), [Destroy it](https://developer.hashicorp.com/terraform/tutorials/aws-get-started/aws-destroy), [What state holds](https://developer.hashicorp.com/terraform/language/state)
- [ ] **Day 307: Scan and fix bad examples** (Defend)
  - Do: Run Checkov on the deliberately bad TerraGoat code. Do not deploy it. Fix three findings.
  - Done when: You explained five findings and three are gone.
  - Links: [GitHub: terragoat](https://github.com/bridgecrewio/terragoat), [GitHub: checkov](https://github.com/bridgecrewio/checkov)
- [ ] **Day 308: Build a secure bucket module** (Make)
  - Do: Write a Terraform module for a bucket with encryption, versioning and no public access. Destroy it afterwards.
  - Done when: Checkov passes, or each remaining finding has a written reason.
  - Links: [Build a module](https://developer.hashicorp.com/terraform/tutorials/modules/module-create), [GitHub: checkov](https://github.com/bridgecrewio/checkov)
- [ ] **Day 309: Write a policy** (Defend)
  - Do: Write one custom Checkov rule and run Checkov on your module in GitHub Actions.
  - Done when: A bad change to the module fails the pull request.
  - Links: [Checkov custom policies](https://www.checkov.io/3.Custom%20Policies/Custom%20Policies%20Overview.html), [GitHub: checkov-action](https://github.com/bridgecrewio/checkov-action)
- [ ] **Day 310: Landing zone design** (Make)
  - Do: Design accounts, networks, logging and break-glass access for a small company.
  - Done when: One page and one diagram.
  - Links: [AWS security pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html)
- **Week 62 quiz**
  1. Why protect the Terraform state file? *Answer: It can contain secrets and a full map of your infrastructure.*
  2. What is the benefit of scanning infrastructure code? *Answer: Mistakes are found before they are deployed.*
  - Say aloud, as in an interview: How would you stop public storage buckets across a company?

#### Week 63: Containers

- [ ] **Day 311: Container risks** (Learn)
  - Do: Read the cheat sheet and list the ten most important rules.
  - Done when: You can explain why mounting the Docker socket is dangerous.
  - Links: [OWASP: Docker Security](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html)
- [ ] **Day 312: A small safe image** (Defend)
  - Do: Rebuild one of your apps with a minimal image and no root user.
  - Done when: The image is smaller and has fewer findings.
  - Links: [GitHub: trivy](https://github.com/aquasecurity/trivy), [Docker: building](https://docs.docker.com/build/building/best-practices/)
- [ ] **Day 313: Know what is inside** (Defend)
  - Do: Create a software bill of materials for it.
  - Done when: You can answer whether it contains a given library.
  - Links: [GitHub: syft](https://github.com/anchore/syft)
- [ ] **Day 314: Runtime detection** (Defend)
  - Do: Read how Falco works and study three default rules.
  - Done when: You can explain what each would catch.
  - Links: [Falco](https://falco.org/docs/getting-started/), [GitHub: falco](https://github.com/falcosecurity/falco)
- [ ] **Day 315: Week review** (Make)
  - Do: Write a container standard for a small team.
  - Done when: Every rule can be checked by a tool.
  - Links: [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
- **Week 63 quiz**
  1. Why not run containers as root? *Answer: If the app is broken into, root makes damage and escape easier.*
  2. What is an SBOM? *Answer: A list of the components inside a piece of software.*
  - Say aloud, as in an interview: How would you secure a container from build to run?

#### Week 64: Kubernetes

- [ ] **Day 316: Kubernetes basics, part 1** (Learn)
  - Do: Do the first half of the interactive basics.
  - Done when: You can explain pod, deployment and service.
  - Links: [Kubernetes basics](https://kubernetes.io/docs/tutorials/kubernetes-basics/)
- [ ] **Day 317: Kubernetes basics, part 2** (Learn)
  - Do: Finish it on a small local kind cluster.
  - Done when: Your app runs locally.
  - Links: [kind](https://kind.sigs.k8s.io/docs/user/quick-start/)
- [ ] **Day 318: Kubernetes Goat** (Attack lab)
  - Do: Do two scenarios on your local cluster.
  - Done when: Both have a fix written down.
  - Links: [Kubernetes Goat](https://madhuakula.com/kubernetes-goat/), [GitHub: kubernetes-goat](https://github.com/madhuakula/kubernetes-goat)
- [ ] **Day 319: Pod security and network rules** (Defend)
  - Do: Apply the restricted standard and a default-deny network policy.
  - Done when: A bad pod is refused.
  - Links: [Pod security](https://kubernetes.io/docs/concepts/security/pod-security-standards/), [Network policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- [ ] **Day 320: K8s LAN Party** (Attack lab)
  - Do: Do the first challenges in the browser.
  - Done when: You can explain what each one abused.
  - Links: [K8s LAN Party](https://k8slanparty.com/), [OWASP: Kubernetes Security](https://cheatsheetseries.owasp.org/cheatsheets/Kubernetes_Security_Cheat_Sheet.html)
- **Week 64 quiz**
  1. Are Kubernetes Secrets encrypted by default? *Answer: Not in the data store. They are only encoded unless you turn on encryption at rest.*
  2. What does default-deny networking do? *Answer: Blocks traffic unless a rule allows it.*
  - Say aloud, as in an interview: What are the first five things you check in a Kubernetes cluster?

#### Week 65: Pipelines and supply chain

- [ ] **Day 321: Supply chain risks** (Learn)
  - Do: Read the SLSA levels.
  - Done when: You can explain provenance.
  - Links: [SLSA](https://slsa.dev/spec/v1.2/)
- [ ] **Day 322: Secure GitHub Actions** (Defend)
  - Do: Apply the secure use guide to one repo: pinned actions and minimal tokens.
  - Done when: Every action is pinned and the token is read-only.
  - Links: [GitHub: secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [ ] **Day 323: Pipeline lab** (Attack lab)
  - Do: Do one easy scenario in CI/CD Goat if your Mac has enough memory. Otherwise study its write-up.
  - Done when: You can explain the flaw and the fix.
  - Links: [GitHub: cicd-goat](https://github.com/cider-security-research/cicd-goat)
- [ ] **Day 324: Add security checks** (Defend)
  - Do: Add secret, dependency and code scanning to your pipeline.
  - Done when: A planted fake secret blocks the merge.
  - Links: [GitHub: gitleaks](https://github.com/gitleaks/gitleaks), [GitHub security features](https://docs.github.com/en/code-security/getting-started/github-security-features)
- [ ] **Day 325: Sign what you ship** (Defend)
  - Do: Sign an image and verify the signature before running it.
  - Done when: An unsigned image is refused.
  - Links: [GitHub: cosign](https://github.com/sigstore/cosign)
- **Week 65 quiz**
  1. Why pin an action to a commit hash? *Answer: A tag can be moved to different code.*
  2. What does provenance show? *Answer: Where, how and from what source something was built.*
  - Say aloud, as in an interview: A popular package was compromised. How do you know whether you are affected?

#### Week 66: Securing AI systems

- [ ] **Day 326: Indirect prompt injection** (Attack lab)
  - Do: Do two labs.
  - Done when: Both are solved.
  - Links: [Read: Indirect prompt injection](https://portswigger.net/web-security/llm-attacks#838DAFCD3F8F5872CB4E43F52866FCEC), [Lab: indirect prompt injection](https://portswigger.net/web-security/llm-attacks/lab-indirect-prompt-injection), [Lab: exploiting insecure output handling in llms](https://portswigger.net/web-security/llm-attacks/lab-exploiting-insecure-output-handling-in-llms)
- [ ] **Day 327: MCP servers, part 1** (Attack lab)
  - Do: Read the topic and do two labs on tool servers.
  - Done when: You can explain why hiding a tool is not protection.
  - Links: [Read: Hidden tools are not restricted tools](https://portswigger.net/web-security/mcp#hidden-tools-are-not-restricted-tools), [Lab: mcp server hides tools without restricting them](https://portswigger.net/web-security/mcp/lab-mcp-server-hides-tools-without-restricting-them), [Lab: broken access control in an mcp tool](https://portswigger.net/web-security/mcp/lab-broken-access-control-in-an-mcp-tool)
- [ ] **Day 328: MCP servers, part 2** (Attack lab)
  - Do: Do two more labs.
  - Done when: Both are solved.
  - Links: [Read: Authentication that fails open](https://portswigger.net/web-security/mcp#authentication-that-fails-open), [Lab: mcp server authentication fails open](https://portswigger.net/web-security/mcp/lab-mcp-server-authentication-fails-open), [Lab: sql injection in an mcp tool](https://portswigger.net/web-security/mcp/lab-sql-injection-in-an-mcp-tool)
- [ ] **Day 329: Build a safe MCP server** (Defend)
  - Do: Build a tiny server with real authorization and strict input checks.
  - Done when: Tests prove a user cannot reach another user's data.
  - Links: [MCP security](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices)
- [ ] **Day 330: AI threat framework** (Learn)
  - Do: Explore MITRE ATLAS and map your four labs to it.
  - Done when: Each lab has a technique ID.
  - Links: [MITRE ATLAS](https://atlas.mitre.org/)
- **Week 66 quiz**
  1. Is hiding a tool from the list an access control? *Answer: No. The server must check permission on every call.*
  2. Why treat model output as untrusted? *Answer: Its input may have been shaped by an attacker.*
  - Say aloud, as in an interview: How would you review an AI feature before launch?

#### Week 67: Project 6: secure delivery

- [ ] **Day 331: Threat model** (Make)
  - Do: Model the deployment of one of your apps, from commit to production.
  - Done when: You have a ranked list of ten threats.
  - Links: [OWASP: Threat Modeling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), [OWASP: CI CD Security](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html)
- [ ] **Day 332: Secure the pipeline** (Defend)
  - Do: Add scanning, signing and approvals.
  - Done when: A bad commit cannot reach the deploy step.
  - Links: [SLSA](https://slsa.dev/spec/v1.2/)
- [ ] **Day 333: Harden the runtime** (Defend)
  - Do: Deploy to a local cluster with least privilege.
  - Done when: The strict pod policy accepts it.
  - Links: [Pod security](https://kubernetes.io/docs/concepts/security/pod-security-standards/)
- [ ] **Day 334: Add detection** (Defend)
  - Do: Send logs somewhere searchable and write three alerts.
  - Done when: You triggered and handled each one.
  - Links: [Falco](https://falco.org/docs/getting-started/)
- [ ] **Day 335: Publish** (Make)
  - Do: Write the README with a diagram and the threats you handled.
  - Done when: The repo is public.
  - Links: [OpenSSF Scorecard](https://scorecard.dev/)
- **Week 67 quiz**
  1. When should a scan block a merge? *Answer: When the finding is serious and reliable. Otherwise warn.*
  2. What does signing an image give you? *Answer: Proof of who published it and that it has not changed.*
  - Say aloud, as in an interview: How do you add security without slowing developers down?

#### Week 68: Cloud checkpoint

- [ ] **Day 336: Cloud Hunting Games** (Defend)
  - Do: Solve as many challenges as you can in one session.
  - Done when: You wrote a timeline of the case.
  - Links: [Cloud Hunting Games](https://www.cloudhuntinggames.com/)
- [ ] **Day 337: EKS Cluster Games** (Attack lab)
  - Do: Try the first challenges.
  - Done when: You can explain each weak permission.
  - Links: [EKS Cluster Games](https://eksclustergames.com/)
- [ ] **Day 338: A second cloud** (Learn)
  - Do: Learn how Microsoft Entra differs from AWS IAM.
  - Done when: You made a comparison table.
  - Links: [Microsoft Entra](https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra)
- [ ] **Day 339: Catch-up day** (Learn)
  - Do: Finish what is open, then delete everything left in your AWS account.
  - Done when: Your open list is empty and the AWS bill is zero.
  - Links: [Cloud labs list](https://github.com/iknowjason/Awesome-CloudSec-Labs)
- [ ] **Day 340: Checkpoint 6** (Make)
  - Do: Explain how you would secure a new cloud company in its first 30 days.
  - Done when: You can defend the order of every step.
  - Links: [AWS security pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html)
- **Week 68 quiz**
  1. What is break-glass access? *Answer: Emergency access that is protected, logged and rarely used.*
  2. Why use separate accounts for production and testing? *Answer: A mistake or break-in in one does not reach the other.*
  - Say aloud, as in an interview: You join a start-up as its first security engineer. What is your 30-day plan?

### Phase 7: Advanced practice

Find new classes of problems and design systems that resist them.

**You finish with:** Custom analysis rules and a full security architecture.

**Optional weekend challenge:** [Join a weekend CTF for two hours](https://ctftime.org/)

#### Week 69: Expert web labs, part 1

- [ ] **Day 341: HTTP/2 smuggling** (Attack lab)
  - Do: Read the advanced topic and try one lab.
  - Done when: You can explain the downgrade problem.
  - Links: [Read: H2.CL vulnerabilities](https://portswigger.net/web-security/request-smuggling/advanced#h2-cl-vulnerabilities), [Lab: request smuggling h2 cl request smuggling](https://portswigger.net/web-security/request-smuggling/advanced/lab-request-smuggling-h2-cl-request-smuggling)
- [ ] **Day 342: Single-endpoint races** (Attack lab)
  - Do: Do two advanced race labs.
  - Done when: You can explain what made the timing reliable.
  - Links: [Lab: race conditions single endpoint](https://portswigger.net/web-security/race-conditions/lab-race-conditions-single-endpoint), [Lab: race conditions multi endpoint](https://portswigger.net/web-security/race-conditions/lab-race-conditions-multi-endpoint)
- [ ] **Day 343: OAuth, advanced** (Attack lab)
  - Do: Do two labs.
  - Done when: You wrote the exact check that was missing.
  - Links: [Lab: oauth account hijacking via redirect uri](https://portswigger.net/web-security/oauth/lab-oauth-account-hijacking-via-redirect-uri), [Lab: oauth stealing oauth access tokens via an open redirect](https://portswigger.net/web-security/oauth/lab-oauth-stealing-oauth-access-tokens-via-an-open-redirect)
- [ ] **Day 344: JWT, advanced** (Attack lab)
  - Do: Do the algorithm confusion lab.
  - Done when: You can explain it to a developer.
  - Links: [Read: Performing an algorithm confusion attack](https://portswigger.net/web-security/jwt/algorithm-confusion#performing-an-algorithm-confusion-attack), [Lab: jwt authentication bypass via algorithm confusion](https://portswigger.net/web-security/jwt/algorithm-confusion/lab-jwt-authentication-bypass-via-algorithm-confusion)
- [ ] **Day 345: Review checklist** (Defend)
  - Do: Turn this week into a code review checklist.
  - Done when: Every item is a question with a yes or no answer.
  - Links: [OWASP ASVS](https://asvs.owasp.org/)
- **Week 69 quiz**
  1. What is HTTP/2 downgrading? *Answer: A front server speaks HTTP/2 to the user but HTTP/1.1 to the back end.*
  2. What is algorithm confusion? *Answer: The server checks a token with a different algorithm than it was meant to use.*
  - Say aloud, as in an interview: What do you look for when you review login code?

#### Week 70: Code review and static analysis

- [ ] **Day 346: Semgrep** (Learn)
  - Do: Learn to write a rule.
  - Done when: Your rule finds one bad pattern.
  - Links: [Semgrep rules](https://docs.semgrep.dev/writing-rules/overview)
- [ ] **Day 347: Rules from your own bugs** (Defend)
  - Do: Write three rules for flaws you fixed in Project 3.
  - Done when: Each has a good and a bad test case.
  - Links: [Semgrep rules](https://docs.semgrep.dev/writing-rules/overview)
- [ ] **Day 348: CodeQL** (Learn)
  - Do: Learn queries for JavaScript.
  - Done when: You ran one query on your own code.
  - Links: [CodeQL for JavaScript](https://codeql.github.com/docs/codeql-language-guides/codeql-for-javascript/)
- [ ] **Day 349: Follow the data** (Defend)
  - Do: Write a CodeQL query that tracks input to a dangerous function.
  - Done when: It finds your planted bug.
  - Links: [CodeQL queries](https://codeql.github.com/docs/writing-codeql-queries/codeql-queries/), [GitHub Security Lab](https://securitylab.github.com/ctf/)
- [ ] **Day 350: Learn from a real fix** (Make)
  - Do: Pick a public advisory in a JS library, read the patch, and write a rule for that pattern.
  - Done when: Your rule finds the old version and not the new.
  - Links: [GitHub advisories](https://github.com/advisories)
- **Week 70 quiz**
  1. What is taint analysis? *Answer: Following untrusted input from its source to a dangerous function.*
  2. How does Semgrep differ from CodeQL? *Answer: Semgrep matches code patterns quickly. CodeQL queries a database of the code for deeper analysis.*
  - Say aloud, as in an interview: How would you stop one type of bug across 200 repositories?

#### Week 71: Fuzzing and vulnerability research

- [ ] **Day 351: How fuzzing works** (Learn)
  - Do: Read Google's introduction.
  - Done when: You can explain coverage guidance.
  - Links: [GitHub: fuzzing](https://github.com/google/fuzzing)
- [ ] **Day 352: Fuzz your own parser** (Defend)
  - Do: Fuzz your Python log analyzer from Project 1.
  - Done when: It ran for 30 minutes and you fixed or explained every crash.
  - Links: [Atheris](https://github.com/google/atheris)
- [ ] **Day 353: Read original research** (Learn)
  - Do: Read one winner from the yearly top ten web techniques.
  - Done when: You summarised the idea, not only the result.
  - Links: [Top 10 of 2025](https://portswigger.net/research/top-10-web-hacking-techniques-of-2025)
- [ ] **Day 354: How researchers think** (Learn)
  - Do: Read one Project Zero post slowly.
  - Done when: You wrote down the question that led to the discovery.
  - Links: [Project Zero](https://projectzero.google/)
- [ ] **Day 355: Responsible disclosure** (Learn)
  - Do: Learn how to report a flaw and what a bug bounty scope allows.
  - Done when: You can explain what you may not test.
  - Links: [Google Bug Hunters](https://bughunters.google.com/learn), [OWASP: Vulnerability Disclosure](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html)
- **Week 71 quiz**
  1. What does coverage-guided fuzzing do? *Answer: Keeps inputs that reach new code and changes them further.*
  2. What is responsible disclosure? *Answer: Telling the owner privately and giving time to fix before details are public.*
  - Say aloud, as in an interview: You find a flaw in a product you use. What do you do?

#### Week 72: Security architecture

- [ ] **Day 356: Design principles** (Learn)
  - Do: Read the design chapters of Google's book.
  - Done when: You can explain least privilege, resilience and understandability.
  - Links: [Chapter 5: least privilege](https://google.github.io/building-secure-and-reliable-systems/raw/ch05.html), [Chapter 6: understandability](https://google.github.io/building-secure-and-reliable-systems/raw/ch06.html), [Chapter 8: resilience](https://google.github.io/building-secure-and-reliable-systems/raw/ch08.html)
- [ ] **Day 357: Threat modelling in depth** (Defend)
  - Do: Do Microsoft's module and use STRIDE on a payment flow.
  - Done when: You found at least twelve threats.
  - Links: [Microsoft: threat modeling](https://learn.microsoft.com/en-us/training/modules/tm-introduction-to-threat-modeling/)
- [ ] **Day 358: Design login for a bank** (Defend)
  - Do: Design login, recovery and session handling using NIST's guidance.
  - Done when: You wrote down what you traded for usability.
  - Links: [NIST SP 800-63-4](https://pages.nist.gov/800-63-4/)
- [ ] **Day 359: Design for failure** (Defend)
  - Do: Take your design and assume one part is compromised. Limit the damage.
  - Done when: No single failure exposes all customers.
  - Links: [Chapter 9: recovery](https://google.github.io/building-secure-and-reliable-systems/raw/ch09.html), [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final)
- [ ] **Day 360: Decision records** (Make)
  - Do: Write three architecture decision records.
  - Done when: Each lists rejected options and why.
  - Links: [ADR templates](https://adr.github.io/)
- **Week 72 quiz**
  1. What does STRIDE stand for? *Answer: Spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege.*
  2. Why write a decision record? *Answer: So others know what was chosen, what was rejected and why.*
  - Say aloud, as in an interview: Design a secure login system for a bank.

#### Week 73: Running a security programme

- [ ] **Day 361: Controls and priorities** (Learn)
  - Do: Read the CIS Controls and choose the first ten for a small firm.
  - Done when: You can defend what you left out.
  - Links: [CIS Controls](https://www.cisecurity.org/controls)
- [ ] **Day 362: Measure what matters** (Defend)
  - Do: Define five metrics, such as time to detect and time to patch.
  - Done when: Each one leads to a decision.
  - Links: [NIST CSF](https://www.nist.gov/cyberframework)
- [ ] **Day 363: Learn from big failures** (Learn)
  - Do: Read one public review of a major breach.
  - Done when: You separated the trigger from the deeper causes.
  - Links: [CISA: review board](https://www.cisa.gov/resources-tools/groups/cyber-safety-review-board-csrb)
- [ ] **Day 364: One-year strategy** (Defend)
  - Do: Write a one-year plan and budget for your fictional company.
  - Done when: An executive could approve it from page one.
  - Links: [CIS Controls](https://www.cisecurity.org/controls)
- [ ] **Day 365: Defend it** (Make)
  - Do: Present it to someone and answer hard questions.
  - Done when: You changed the plan because of a question.
  - Links: [NIST CSF](https://www.nist.gov/cyberframework)
- **Week 73 quiz**
  1. What makes a metric useful? *Answer: Someone makes a decision because of it.*
  2. How do a trigger and a root cause differ? *Answer: The trigger starts the incident. The root cause made it possible.*
  - Say aloud, as in an interview: How would you convince a manager to fund a security project?

#### Week 74: Expert web labs, part 2

- [ ] **Day 366: Cache attacks, advanced** (Attack lab)
  - Do: Do two implementation flaw labs.
  - Done when: Both are solved.
  - Links: [Read: Unkeyed query string](https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws#unkeyed-query-string), [Read: Cache parameter cloaking](https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws#cache-parameter-cloaking), [Lab: web cache poisoning unkeyed query](https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws/lab-web-cache-poisoning-unkeyed-query), [Lab: web cache poisoning param cloaking](https://portswigger.net/web-security/web-cache-poisoning/exploiting-implementation-flaws/lab-web-cache-poisoning-param-cloaking)
- [ ] **Day 367: Server-side prototype pollution** (Attack lab)
  - Do: Do two advanced labs.
  - Done when: You can explain detection without visible output.
  - Links: [Read: Detecting server-side prototype pollution via polluted property reflection](https://portswigger.net/web-security/prototype-pollution/server-side#7ED3893A6DE7C2F119A558B911153D0F), [Lab: detecting server side prototype pollution without polluted property reflection](https://portswigger.net/web-security/prototype-pollution/server-side/lab-detecting-server-side-prototype-pollution-without-polluted-property-reflection), [Lab: bypassing flawed input filters for server side prototype pollution](https://portswigger.net/web-security/prototype-pollution/server-side/lab-bypassing-flawed-input-filters-for-server-side-prototype-pollution)
- [ ] **Day 368: Combining small flaws** (Attack lab)
  - Do: Do the combined cache lab.
  - Done when: You can explain why low-risk findings matter together.
  - Links: [Lab: web cache poisoning combining vulnerabilities](https://portswigger.net/web-security/web-cache-poisoning/exploiting-design-flaws/lab-web-cache-poisoning-combining-vulnerabilities)
- [ ] **Day 369: Mystery labs** (Attack lab)
  - Do: Solve two at practitioner level without hints.
  - Done when: Both are solved.
  - Links: [Mystery lab](https://portswigger.net/web-security/mystery-lab-challenge)
- [ ] **Day 370: Checkpoint 7** (Make)
  - Do: Review a 300-line pull request in an open-source project for security, privately and in writing.
  - Done when: You listed risks, evidence and suggested fixes.
  - Links: [GitHub: juice-shop](https://github.com/juice-shop/juice-shop)
- **Week 74 quiz**
  1. Why combine low-risk findings? *Answer: Together they can form a serious attack path.*
  2. What makes review feedback useful? *Answer: Clear evidence, impact and a practical fix.*
  - Say aloud, as in an interview: Tell me about a disagreement over a technical decision.

## Level 4: Expert

Bring everything together alone, then get ready for the OSCP exam.

### Phase 8: Capstone

Defend one company end to end, alone.

**You finish with:** A public portfolio project and a 20-minute talk.

**Optional weekend challenge:** [Rest, or polish your capstone](https://ctftime.org/)

#### Week 75: Build and model

- [ ] **Day 371: Define the company** (Make)
  - Do: Choose an app of yours as the company's product. Write scope, assets and risks.
  - Done when: One page, agreed with yourself.
  - Links: [NIST CSF](https://www.nist.gov/cyberframework)
- [ ] **Day 372: Threat model it** (Make)
  - Do: Cover the app, identity, cloud and pipeline.
  - Done when: Twenty threats, ranked.
  - Links: [OWASP: Threat Modeling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)
- [ ] **Day 373: Build the secure version** (Defend)
  - Do: Set up the app, pipeline and logging locally.
  - Done when: One command starts it.
  - Links: [Docker: learn](https://docs.docker.com/learn/)
- [ ] **Day 374: Harden it** (Defend)
  - Do: Apply your own checklists from every phase.
  - Done when: Every checklist is done or has a written exception.
  - Links: [OWASP ASVS](https://asvs.owasp.org/)
- [ ] **Day 375: Test plan** (Make)
  - Do: Plan which ten techniques you will test and what you expect to see.
  - Done when: Each has a safe test and a stop rule.
  - Links: [GitHub: atomic-red-team](https://github.com/redcanaryco/atomic-red-team)
- **Week 75 quiz**
  1. What does an accepted risk need? *Answer: An owner, a reason and a review date.*
  2. Why define scope first? *Answer: It keeps the work finishable and the results honest.*
  - Say aloud, as in an interview: How do you decide what not to secure?

#### Week 76: Test and detect

- [ ] **Day 376: Assess your own app, part 1** (Attack lab)
  - Do: Test access control, login and input handling on your local copy.
  - Done when: Every finding has evidence.
  - Links: [OWASP testing guide](https://wstg.owasp.org/stable/)
- [ ] **Day 377: Assess your own app, part 2** (Attack lab)
  - Do: Test configuration, pipeline and containers.
  - Done when: Every finding has a severity you can defend.
  - Links: [CVSS 4.0](https://www.first.org/cvss/v4.0/specification-document)
- [ ] **Day 378: Run the planned tests** (Defend)
  - Do: Run your ten safe tests and record what was seen.
  - Done when: You have a hit or miss for each.
  - Links: [GitHub: atomic-red-team](https://github.com/redcanaryco/atomic-red-team)
- [ ] **Day 379: Close the gaps** (Defend)
  - Do: Write or fix detections for every miss.
  - Done when: A second run catches at least eight of ten.
  - Links: [GitHub: sigma](https://github.com/SigmaHQ/sigma)
- [ ] **Day 380: Fix the findings** (Defend)
  - Do: Fix the top findings, with tests.
  - Done when: No high-risk finding is open.
  - Links: [OWASP ASVS](https://asvs.owasp.org/)
- **Week 76 quiz**
  1. Why retest after a fix? *Answer: To confirm that it works and broke nothing else.*
  2. What does a missed detection teach you? *Answer: Whether data, logic or tuning was the problem.*
  - Say aloud, as in an interview: How do you measure whether security is improving?

#### Week 77: Respond and report

- [ ] **Day 381: Surprise incident** (Defend)
  - Do: Ask a friend to choose one of your tests at random, then investigate from logs only.
  - Done when: You found which one, and when it began.
  - Links: [NIST SP 800-61r3](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [ ] **Day 382: Incident report** (Make)
  - Do: Write the timeline, cause, impact and actions.
  - Done when: Every claim points to a log line.
  - Links: [Google SRE: postmortems](https://sre.google/sre-book/postmortem-culture/)
- [ ] **Day 383: Assessment report** (Make)
  - Do: Write the full security report.
  - Done when: It has an executive page and technical detail.
  - Links: [Public reports](https://github.com/juliocesarfort/public-pentesting-reports)
- [ ] **Day 384: Architecture document** (Make)
  - Do: Document the design, trade-offs and remaining risks.
  - Done when: You named three risks you chose to accept.
  - Links: [ADR templates](https://adr.github.io/)
- [ ] **Day 385: Peer review** (Make)
  - Do: Ask someone more experienced to criticise it.
  - Done when: You fixed their top three points.
  - Links: [Find local events](https://ctftime.org/)
- **Week 77 quiz**
  1. What must every claim in an incident report have? *Answer: Evidence.*
  2. What should you admit in an architecture document? *Answer: The remaining risks and why they are accepted.*
  - Say aloud, as in an interview: What was the hardest part of your capstone, and what would you change?

#### Week 78: Publish and choose your specialty

- [ ] **Day 386: Publish the project** (Make)
  - Do: Remove all secrets and publish the repo with a clear README.
  - Done when: A secret scan is clean.
  - Links: [GitHub: gitleaks](https://github.com/gitleaks/gitleaks)
- [ ] **Day 387: Tell the story** (Make)
  - Do: Write a blog post on one hard problem you solved.
  - Done when: It is public.
  - Links: [GitHub Pages](https://docs.github.com/en/pages/quickstart)
- [ ] **Day 388: Give the talk** (Make)
  - Do: Present the project for 20 minutes to a club, class or recording.
  - Done when: You have a recording and one lesson.
  - Links: [Notes repo](https://github.com/)
- [ ] **Day 389: Choose your specialty** (Learn)
  - Do: Look at which days you enjoyed and did best. Pick one area to go deep in.
  - Done when: You wrote down one area and why.
  - Links: [ATT&CK](https://attack.mitre.org/)
- [ ] **Day 390: Day 390** (Make)
  - Do: Compare yourself with Day 1, then set your first three expert track goals.
  - Done when: Three goals have dates.
  - Links: [Google Bug Hunters](https://bughunters.google.com/learn)
- **Week 78 quiz**
  1. What must you check before publishing a repo? *Answer: Secrets, personal data and its Git history.*
  2. What shows expertise better than a certificate? *Answer: Work that other professionals use and trust.*
  - Say aloud, as in an interview: Where do you want to be an expert in three years, and what is your next step?

### OSCP: Exam preparation

Know the rules, practise alone and write it up.

- [ ] **Exam rules and scoring.** Since 1 December 2026 you need 400 on a 100 to 500 scale, not 70 points.
  - References: [Exam guide](https://help.offsec.com/hc/en-us/articles/360040165632), [Scoring FAQ](https://help.offsec.com/hc/en-us/articles/54589877508884-OSCP-Equated-Scaled-Scoring-FAQ), [Exam FAQ](https://help.offsec.com/hc/en-us/articles/4412170923924-OSCP-Exam-FAQ)
  - Terms:
    - **Scaled score:** A score adjusted for how hard your exam set was, so every candidate meets the same standard.
    - **Proctored:** Someone watches your screen and webcam during the exam.
- [ ] **Practice machines.** OffSec machines, Linux only, free for 3 hours a day.
  - Practice: [Proving Grounds Play](https://www.offsec.com/labs/play/)
  - Terms:
    - **Foothold:** The first limited access to a machine. On the exam's standalone machines it is worth 10 of the 20 points.
    - **Shell:** A command line on another computer.
    - **Proof file:** A small text file, local.txt or proof.txt, that shows how far you got.
- [ ] **Exam-style reports.** Weak documentation can cost all the points for a machine.
  - Lessons: [Documentation and Reporting](https://academy.hackthebox.com/course/preview/documentation--reporting)
  - Terms:
    - **Finding:** One problem in a report, with its evidence, impact and fix.
    - **Remediation:** The steps that fix a problem.
    - **Reproducible:** Written so clearly that another person can repeat your steps and get the same result.

## OSCP+ Practical Completion Track (37 sessions, including 3 mock assessments)

This is an **additional OSCP-focused track**. It does not replace, renumber, or add days to the 390-day security-engineering curriculum above. Complete Phase 4 before starting the advanced AD and network exercises. Keep all practical work inside the named training platforms, disposable virtual machines, or other systems for which you have explicit permission.

**Official coverage reference:** [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge) and [PEN-200 course overview](https://www.offsec.com/courses/pen-200/). Use the current [OSCP+ Candidate Handbook and exam guide](https://help.offsec.com/hc/en-us/articles/360040165632) for exam rules; do not rely on old forum posts for format or scoring.

**How to use this track:** Each session has a practical deliverable. Spend 60–90 minutes on normal sessions. The three mock assessments are deliberately longer and should be scheduled as separate practice events. Do not mark a topic complete just because you watched a video: complete its lab and save notes/evidence.

**Cost guide:** `Free` means the linked resource has a free access route; room availability can change. `Student plan` means the HTB Academy student subscription is required for the linked Academy module. `OffSec lab` means the most complete practical exercise may require PEN-200 access. PG Play is free for three hours per day and its machines are Linux-only; it is not a replacement for Windows practice.

### Week 1: Reporting, reconnaissance, and vulnerability assessment

- [ ] **OSCP Day 1: Build your penetration-testing notes and report template** (Make)
  - Do: Create a reusable engagement folder with scope, assumptions, timestamps, commands, screenshots, evidence, findings, remediation, and an executive summary. Practise taking a screenshot and linking it to a numbered step.
  - Done when: A second person can follow one short lab write-up and reproduce the finding.
  - Links: [OffSec Body of Knowledge: report writing](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), [Public penetration-testing reports](https://github.com/juliocesarfort/public-pentesting-reports)
- [ ] **OSCP Day 2: Passive information gathering** (Learn)
  - Do: In a permitted lab scope, gather domain, DNS, web-server, certificate, and public-source information without directly probing the target. Record which facts are confirmed and which are hypotheses.
  - Done when: Your notes contain an asset map and explain the difference between passive and active information gathering.
  - Links: [HTB Academy: Footprinting](https://academy.hackthebox.com/course/preview/footprinting) (Student plan), [OffSec Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [ ] **OSCP Day 3: Active service enumeration** (Attack lab)
  - Do: Enumerate only a designated lab target. Practise TCP/UDP scanning with Nmap and Netcat, then follow up on DNS, SMB, SMTP, and SNMP services. Record service versions, useful responses, and unanswered questions.
  - Done when: You have a service-by-service enumeration table and can explain why an initial port scan is not complete enumeration.
  - Links: [HTB Academy: Network Enumeration with Nmap](https://academy.hackthebox.com/course/preview/network-enumeration-with-nmap) (Student plan), [Nmap reference guide](https://nmap.org/book/man.html), [TryHackMe: Nmap](https://tryhackme.com/room/nmap01) (free-room access may vary)
- [ ] **OSCP Day 4: Vulnerability scanning and validation** (Attack lab)
  - Do: Learn scan types, authenticated versus unauthenticated scans, Nessus installation/components/plugins, and Nmap NSE. Where Nessus access is unavailable, use OpenVAS for the practical scan. Compare scanner output with manual service enumeration and reject false positives.
  - Done when: You have a short report that separates confirmed vulnerabilities from scanner-only leads.
  - Links: [HTB Academy: Vulnerability Assessment](https://academy.hackthebox.com/course/preview/vulnerability-assessment) (Student plan), [Nmap NSE documentation](https://nmap.org/book/nse.html), [NVD](https://nvd.nist.gov/)
- [ ] **OSCP Day 5: Locate and assess public exploits** (Attack lab)
  - Do: For a vulnerable service in a lab, identify candidate public exploits using search engines, Exploit-DB, SearchSploit, and relevant Nmap NSE scripts. Compare affected versions and prerequisites, inspect the source before execution, and record why an exploit is or is not applicable. Never run an unreviewed proof of concept.
  - Done when: Your notes include the source, affected version, prerequisites, safety concerns, and a reasoned decision to test or reject it.
  - Links: [Exploit-DB](https://www.exploit-db.com/), [SearchSploit documentation](https://www.exploit-db.com/searchsploit), [OffSec Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)

### Week 2: Client-side attacks and exploit modification

- [ ] **OSCP Day 6: Client-side reconnaissance and fingerprinting** (Learn)
  - Do: Study how to identify the target client environment, application versions, file associations, and relevant security controls before choosing a client-side test. Use only a disposable Windows VM.
  - Done when: You can explain what client fingerprinting tells you and what it does not prove.
  - Links: [OffSec Body of Knowledge: Client-Side Attacks](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), [OffSec PEN-200 24-week learning plan](https://help.offsec.com/hc/en-us/articles/15545672357780-OffSec-PEN-200-Learning-Plan-24-Week)
- [ ] **OSCP Day 7: Microsoft Office client-side attack concepts** (Attack lab)
  - Do: In an isolated Windows VM, study the security implications of Office documents and macro-enabled files. Use a harmless demonstration that displays a message or opens a benign local application; do not use real malware or send files to other people.
  - Done when: Your notes explain the attack prerequisites, the user interaction required, and the defensive controls that reduce risk.
  - Links: [OffSec Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), [Microsoft Office macro security](https://learn.microsoft.com/en-us/deployoffice/security/internet-macros-blocked)
- [ ] **OSCP Day 8: Windows Library files and shortcuts** (Attack lab)
  - Do: Learn how Windows Library files and shortcuts can be abused in client-side scenarios. Reproduce only a harmless proof of concept in your disposable VM and document the user interaction and resulting process activity.
  - Done when: You can describe the trust boundary being abused and show the defensive indicators in your notes.
  - Links: [OffSec Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), [Microsoft Windows security documentation](https://learn.microsoft.com/en-us/windows/security/)
- [ ] **OSCP Day 9: Fix and troubleshoot a web exploit** (Make)
  - Do: Take a deliberately vulnerable lab proof of concept. Read the code, identify assumptions about URL, parameters, headers, versions, and dependencies, then make it work reliably against the lab or document why it cannot.
  - Done when: Your modified proof of concept has a clear usage note, a reproducible test, and a record of what you changed.
  - Links: [OffSec Body of Knowledge: Fixing Exploits](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), [Exploit-DB](https://www.exploit-db.com/)
- [ ] **OSCP Day 10: Understand and modify a memory-corruption exploit** (Attack lab)
  - Do: In a purpose-built binary-exploitation lab, review high-level buffer-overflow concepts, target architecture, offsets, compiler requirements, and cross-compilation. Modify a provided lab proof of concept to match the lab's stated environment; do not test it against real services.
  - Done when: The adapted proof of concept works in the isolated challenge and you can explain the environment-specific changes.
  - Links: [pwn.college: Binary Exploitation](https://pwn.college/intro-to-cybersecurity/binary-exploitation/), [OffSec Body of Knowledge: Fixing Exploits](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)

### Week 3: Antivirus concepts, password attacks, and privilege escalation

- [ ] **OSCP Day 11: Understand antivirus components and detection engines** (Learn)
  - Do: Study known versus unknown threats, signatures, heuristics, behavioural detection, on-disk scanning, and in-memory monitoring. Make a comparison table of what each detection approach can and cannot observe.
  - Done when: You can explain why a file may be missed by one detection method but detected by another.
  - Links: [OffSec Body of Knowledge: Antivirus Evasion](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), [Microsoft Defender Antivirus documentation](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus)
- [ ] **OSCP Day 12: Antivirus-evasion testing in a controlled lab** (Attack lab)
  - Do: Follow the antivirus testing objectives in the official PEN-200 lab if you have access: compare an authorised manual test method with an approved automated method, and observe how the configured detection engine responds. Use only the isolated, disposable lab and its supplied sample artefacts. Record baseline detections, test configuration, and results; do not deploy samples or attempt to bypass protection on systems outside the lab. A free substitute may cover detection concepts but should not be marked as completing the hands-on evasion objective.
  - Done when: You have a test record explaining the detection method under study, the controlled test setup, the observed result, and the defensive lesson. The official PEN-200 lab is the reference for the full practical objective; free public material may not reproduce all of it.
  - Links: [OffSec Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), [OffSec PEN-200 learning plans](https://help.offsec.com/hc/en-us/articles/15545672357780-OffSec-PEN-200-Learning-Plan-24-Week)
- [ ] **OSCP Day 13: Password attacks and password-cracking workflow** (Attack lab)
  - Do: Practise password testing against lab SSH, RDP, and HTTP POST login services; learn wordlist mutation and hash identification; work with NTLM and Net-NTLMv2 examples, SSH key passphrases, and password-manager key-file concepts. Keep rate limits and lockout rules in mind.
  - Done when: You can identify the hash type, select an appropriate lab workflow, and document the result without exposing recovered credentials in a public report.
  - Links: [HTB Academy: Password Attacks](https://academy.hackthebox.com/course/preview/password-attacks) (Student plan), [TryHackMe: Crack the Hash](https://tryhackme.com/room/crackthehash), [TryHackMe: Hydra](https://tryhackme.com/room/hydra)
- [ ] **OSCP Day 14: Linux privilege escalation — complete enumeration** (Attack lab)
  - Do: In a lab, perform manual and automated enumeration of users, groups, file permissions, histories, credentials, cron jobs, SUID files, capabilities, sudo rules, and kernel information. Validate every lead manually.
  - Done when: You can identify and explain a valid privilege-escalation path without relying solely on an automated tool's output.
  - Links: [HTB Academy: Linux Privilege Escalation](https://academy.hackthebox.com/course/preview/linux-privilege-escalation) (Student plan), [TryHackMe: Linux PrivEsc](https://tryhackme.com/room/linuxprivesc)
- [ ] **OSCP Day 15: Windows privilege escalation — complete enumeration** (Attack lab)
  - Do: In a lab, inspect privileges, access controls, sensitive files, PowerShell history, service binaries and DLLs, unquoted paths, scheduled tasks, and other privileged execution paths. Compare manual checks with an automated enumeration tool.
  - Done when: You can explain the vulnerable configuration, prove the privilege boundary crossed, and recommend a fix.
  - Links: [HTB Academy: Windows Privilege Escalation](https://academy.hackthebox.com/course/preview/windows-privilege-escalation) (Student plan), [TryHackMe: Windows PrivEsc](https://tryhackme.com/room/windows10privesc)

### Week 4: Independent machines and core post-exploitation

- [ ] **OSCP Day 16: Independent Linux machine #1** (Attack lab)
  - Do: Start an easy Linux machine in PG Play. Work without a walkthrough. Keep a timestamped record of discovery, foothold, privilege escalation, and proof.
  - Done when: You complete the machine or produce a clear evidence-based write-up of the blocker and next hypotheses.
  - Links: [OffSec Proving Grounds Play](https://www.offsec.com/labs/play/) (Free; three hours per day; Linux machines)
- [ ] **OSCP Day 17: Independent Linux machine #2** (Attack lab)
  - Do: Choose another Linux PG Play machine at a higher difficulty. Do not read hints until you have exhausted your own enumeration checklist.
  - Done when: You complete the machine independently and write a concise attack narrative.
  - Links: [OffSec PG Play access and limits](https://help.offsec.com/hc/en-us/articles/360048613751-Access-PG-Play)
- [ ] **OSCP Day 18: Independent Windows machine #1** (Attack lab)
  - Do: Use a Windows machine in a legitimate training platform. Enumerate services, obtain a foothold, and attempt privilege escalation without walkthroughs.
  - Done when: Your notes include the full initial-access path and a validated privilege-escalation path, or clearly explain the remaining gap.
  - Links: [TryHackMe Windows PrivEsc](https://tryhackme.com/room/windows10privesc), [HTB Academy student subscription](https://help.hackthebox.com/en/articles/7973133-getting-the-student-subscription)
- [ ] **OSCP Day 19: Independent Windows machine #2** (Attack lab)
  - Do: Complete a second Windows lab with a different service or misconfiguration path. Start from a clean target and do not reuse a walkthrough.
  - Done when: You can reproduce the compromise from your own notes and explain why the vulnerability exists.
  - Links: [HTB Academy](https://academy.hackthebox.com/), [TryHackMe](https://tryhackme.com/)
- [ ] **OSCP Day 20: Metasploit and post-exploitation workflow** (Attack lab)
  - Do: Practise auxiliary modules, exploit modules, staged versus non-staged payload concepts, Meterpreter basics, post-exploitation modules, resource scripts, and pivoting in a lab. Check the current exam guide for any restrictions on tool use.
  - Done when: You can explain the module and payload selected, record the evidence, and repeat the workflow from notes.
  - Links: [Metasploit Unleashed](https://www.offsec.com/metasploit-unleashed/), [Metasploit documentation](https://docs.metasploit.com/), [OffSec exam guide](https://help.offsec.com/hc/en-us/articles/360040165632)

### Week 5: Tunneling, pivoting, and Active Directory enumeration

- [ ] **OSCP Day 21: Port redirection and Unix/Linux SSH tunneling** (Attack lab)
  - Do: In a multi-host lab, practise the purpose of port forwarding, use Socat for a lab port forward, and compare local, remote, and dynamic SSH forwarding. Use a permitted lab route and draw the traffic path.
  - Done when: You can select the correct forwarding mode for a stated lab scenario and verify which service becomes reachable.
  - Links: [HTB Academy: Pivoting, Tunneling and Port Forwarding](https://academy.hackthebox.com/course/preview/pivoting-tunneling-and-port-forwarding) (Student plan), [OpenSSH manual](https://man.openbsd.org/ssh)
- [ ] **OSCP Day 22: Windows port forwarding tools** (Attack lab)
  - Do: In the same isolated lab, understand the roles of Windows OpenSSH, Plink, and Netsh portproxy. Compare their configuration requirements and document how to remove the forwarding rule after the exercise.
  - Done when: Your diagram and notes show the source, destination, listening port, and cleanup step.
  - Links: [Microsoft OpenSSH documentation](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh-overview), [Microsoft Netsh portproxy documentation](https://learn.microsoft.com/en-us/windows-server/networking/technologies/netsh/netsh-interface-portproxy)
- [ ] **OSCP Day 23: Advanced HTTP and DNS tunneling concepts** (Attack lab)
  - Do: In an authorized multi-host lab, study how HTTP tunneling with Chisel and DNS tunneling with dnscat2 work, what network conditions they rely on, and how defenders can detect them. Keep the exercise inside the lab and record the traffic path.
  - Done when: You can explain the difference between a basic port forward and an application-layer tunnel and identify relevant defensive telemetry.
  - Links: [HTB Academy: Pivoting, Tunneling and Port Forwarding](https://academy.hackthebox.com/course/preview/pivoting-tunneling-and-port-forwarding) (Student plan), [Chisel](https://github.com/jpillora/chisel), [dnscat2](https://github.com/iagox86/dnscat2)
- [ ] **OSCP Day 24: Active Directory manual enumeration** (Attack lab)
  - Do: In a domain lab, enumerate domain users, groups, computers, logged-on users, permissions, service principal names, and domain shares. Use Windows tools and PowerShell/.NET where appropriate.
  - Done when: Your domain map identifies high-value accounts, hosts, shares, SPNs, and the permissions that deserve further investigation.
  - Links: [HTB Academy: Active Directory Enumeration and Attacks](https://academy.hackthebox.com/course/preview/active-directory-enumeration--attacks) (Student plan), [TryHackMe: Attacktive Directory](https://tryhackme.com/room/attacktivedirectory)
- [ ] **OSCP Day 25: Active Directory automated enumeration** (Attack lab)
  - Do: Collect lab domain data with SharpHound and analyse it in BloodHound. Validate interesting paths manually rather than treating every graph edge as exploitable.
  - Done when: You can explain one plausible path from the starting user to a higher-value account, including each permission dependency.
  - Links: [BloodHound documentation](https://bloodhound.readthedocs.io/), [SharpHound](https://github.com/SpecterOps/SharpHound), [OffSec Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)

### Week 6: Active Directory authentication, lateral movement, and cloud

- [ ] **OSCP Day 26: Understand Active Directory authentication** (Learn)
  - Do: Compare NTLM and Kerberos, cached credentials, service principal names, tickets, and the trust boundaries involved in domain authentication.
  - Done when: You can draw a simplified Kerberos ticket exchange and explain where NTLM is used in your lab.
  - Links: [OffSec Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), [Microsoft Kerberos authentication overview](https://learn.microsoft.com/en-us/windows-server/security/kerberos/kerberos-authentication-overview)
- [ ] **OSCP Day 27: Active Directory authentication attacks** (Attack lab)
  - Do: In a dedicated AD lab, study password attacks, account-option abuse, Kerberos SPN abuse, service-ticket attacks, and the conditions required for credential replication abuse. Record prerequisites and defensive mitigations for each technique.
  - Done when: You can identify which authentication weakness a lab demonstrates and explain the evidence without testing outside the domain lab.
  - Links: [HTB Academy: Active Directory Enumeration and Attacks](https://academy.hackthebox.com/course/preview/active-directory-enumeration--attacks) (Student plan), [OffSec Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [ ] **OSCP Day 28: Active Directory lateral movement** (Attack lab)
  - Do: In a multi-machine domain lab, study WMI, WinRS/WinRM, PsExec, Pass the Hash, Overpass the Hash, and DCOM. For each, record required privileges, network dependencies, and relevant logs.
  - Done when: You can explain which remote-management or authentication mechanism a lab uses and reconstruct the movement path from evidence.
  - Links: [OffSec Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), [Microsoft WinRM documentation](https://learn.microsoft.com/en-us/windows/win32/winrm/portal)
- [ ] **OSCP Day 29: Active Directory persistence concepts** (Attack lab)
  - Do: In a disposable AD domain, study the purpose and detection of Golden Ticket abuse and shadow-copy misuse. Focus on prerequisites, impact, evidence, and remediation; revert the lab after testing.
  - Done when: You can explain the persistence risk and produce a defender-focused detection and remediation note.
  - Links: [OffSec Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), [MITRE ATT&CK: Kerberos tickets](https://attack.mitre.org/techniques/T1558/)
- [ ] **OSCP Day 30: AWS enumeration and basic cloud exploitation** (Attack lab)
  - Do: The current PEN-200 course overview also advertises AWS infrastructure enumeration and attacks. Use an intentionally vulnerable cloud lab or a dedicated test account to study identity, exposed storage, permissions, and misconfiguration. Set a billing alert and remove all resources after the exercise.
  - Done when: You can document the misconfiguration, affected identity/resource, impact, and remediation. Do not use a personal production account or leave lab infrastructure running.
  - Links: [OffSec PEN-200 overview](https://www.offsec.com/courses/pen-200/), [CloudGoat](https://github.com/RhinoSecurityLabs/cloudgoat), [AWS Free Tier and billing guidance](https://aws.amazon.com/free/)

### Week 7: Integrated assessment and reporting

- [ ] **OSCP Day 31: Assemble the pieces — external-to-internal network lab** (Attack lab)
  - Do: Complete a multi-host challenge that combines public-network enumeration, a public-facing web application, credential discovery, a lab-only client-side access scenario, internal-network enumeration, and an AD attack path. Treat each stage as a permitted lab exercise, not a template for testing real organisations. Start with no hints.
  - Done when: You have a host map, attack path, proof for each objective, and a written list of dead ends you ruled out.
  - Links: [OffSec PEN-200 learning plans](https://help.offsec.com/hc/en-us/articles/15545672357780-OffSec-PEN-200-Learning-Plan-24-Week), [HTB Academy](https://academy.hackthebox.com/), [TryHackMe](https://tryhackme.com/)
- [ ] **OSCP Day 32: Independent mixed-machine practice** (Attack lab)
  - Do: Select one Linux and one Windows machine you have not seen before. Work independently and keep a strict time log. Use a lab platform that allows both operating systems; PG Play alone is Linux-only.
  - Done when: You have two independent write-ups and can identify the step that consumed the most time on each machine.
  - Links: [HTB Starting Point](https://app.hackthebox.com/starting-point), [TryHackMe](https://tryhackme.com/), [OffSec PG Play](https://www.offsec.com/labs/play/)
- [ ] **OSCP Day 33: Build the final exam report template** (Make)
  - Do: Prepare sections for scope, methodology, executive summary, findings, impact, reproduction steps, proof/evidence, remediation, and appendices. Check that every screenshot has a useful filename and is referenced from the relevant step.
  - Done when: You can turn a completed lab notebook into a concise, reproducible report without inventing missing evidence.
  - Links: [OffSec Body of Knowledge: report writing](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), [Public penetration-testing reports](https://github.com/juliocesarfort/public-pentesting-reports)
- [ ] **OSCP Day 34: Mock assessment A — standalone machines** (Exam simulation)
  - Do: Run a timed assessment on unfamiliar standalone Linux and Windows targets. Use the current official exam guide to set the rules and available time. Do not use walkthroughs or hints.
  - Done when: You have a time log, proof/evidence, and a report for each target, including honest notes on any incomplete objectives.
  - Links: [OffSec exam guide](https://help.offsec.com/hc/en-us/articles/360040165632), [OffSec PG Play](https://www.offsec.com/labs/play/)
- [ ] **OSCP Day 35: Mock assessment B — Active Directory set** (Exam simulation)
  - Do: Test an unfamiliar multi-machine AD environment from the supplied starting position. Practise the full chain: enumerate, identify an attack path, move laterally, and collect the required proof.
  - Done when: Your report reconstructs the chain and explains each dependency and evidence point.
  - Links: [OffSec AD exam preparation](https://help.offsec.com/hc/en-us/articles/4547917816468-OffSec-OSCP-Exam-with-AD-Preparation), [TryHackMe: Attacktive Directory](https://tryhackme.com/room/attacktivedirectory)
- [ ] **OSCP Day 36: Mock assessment C — full-format simulation** (Exam simulation)
  - Do: When you can access enough unfamiliar targets, simulate the currently published exam structure: three standalone machines plus an Active Directory set. Follow the current candidate handbook for timing, permitted tools, evidence, and submission rules. This is a practice simulation, not a guarantee of matching the live exam.
  - Done when: You complete the simulation without hints and can identify which objectives you would prioritise differently next time.
  - Links: [OffSec PEN-200 course and exam overview](https://www.offsec.com/courses/pen-200/), [OSCP+ Candidate Handbook](https://help.offsec.com/hc/en-us/articles/360040165632)
- [ ] **OSCP Day 37: Report audit and remediation review** (Make)
  - Do: Audit all three mock reports. Check that each claim is reproducible, screenshots prove the relevant step, sensitive data is handled appropriately, and remediation is specific. Revisit the two weakest technical areas and repeat one lab in each.
  - Done when: All reports pass your checklist and you have a short list of remaining weaknesses with a concrete lab for each.
  - Links: [OffSec Body of Knowledge: report writing](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), [OffSec exam guide](https://help.offsec.com/hc/en-us/articles/360040165632)

### OSCP completion gate

Do not label the roadmap “OSCP-ready” just because all 37 boxes are checked. Before booking an exam, confirm that you can:

- [ ] Enumerate an unfamiliar target methodically and validate findings instead of trusting scanner output.
- [ ] Obtain and document initial access on unfamiliar Linux and Windows machines.
- [ ] Escalate privileges on both operating systems and explain the root cause.
- [ ] Enumerate an AD domain, understand its authentication, and demonstrate an authorised lateral-movement path in a lab.
- [ ] Use tunneling and pivoting to reach lab-only internal services and explain the network path.
- [ ] Analyse public exploit code before using it and adapt a lab proof of concept when its assumptions do not match.
- [ ] Explain the client-side and antivirus objectives, including the limits of any free substitute labs.
- [ ] Complete timed mocks and produce clear, reproducible reports with sufficient evidence.

**Free-access limitation:** This track maximises free resources, but it cannot honestly promise that every PEN-200 lab objective is fully reproducible for free. OffSec's official Body of Knowledge is the coverage checklist; some practical AV-evasion and exploit-fixing exercises may require official PEN-200 lab access. HTB Academy modules marked “Student plan” are discounted but not free. PG Play is a useful free option, but its current free machines are Linux-only and time-limited. Verify platform access and exam rules before relying on any individual lab.

---

## Interview prep: use it any time after week 9

- [ ] **One-page CV.** Put your two strongest projects first. Each line says what you did and what changed. [GitHub profile guide](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme)
- [ ] **Networking and web answers.** Answer five questions aloud, two minutes each. Record yourself once. [Interview notes: networking](https://github.com/gracenolan/Notes/blob/master/interview-study-notes-for-security-engineering.md#networking)
- [ ] **Coding under time.** Solve one log-parsing problem in Python in 30 minutes, talking as you work. [Interview notes: security coding](https://github.com/gracenolan/Notes/blob/master/interview-study-notes-for-security-engineering.md#security-themed-coding-challenges)
- [ ] **Three project stories.** For each project: the problem, what you did, the result, and what you would change. [Interview notes: learning tips](https://github.com/gracenolan/Notes/blob/master/interview-study-notes-for-security-engineering.md#learning-tips)
- [ ] **Incident scenario.** Talk through a stolen account: check, contain, investigate, recover, tell people. [Google SRE: incidents](https://sre.google/workbook/incident-response/)
- [ ] **Mock interview.** Ask a friend to pick ten of the weekly interview questions and be strict. [Interview notes: full list](https://github.com/gracenolan/Notes/blob/master/interview-study-notes-for-security-engineering.md)

## Expert track: after day 390

- [ ] **Months 1-3: Contribute.** Get five accepted contributions to public detection rules, security tools or documentation.
- [ ] **Months 1-6: Go deep.** Spend 80% of your time on one specialty. Recreate and explain ten published pieces of work in it.
- [ ] **Months 4-9: Do it for real.** Work real incidents, reviews or designs in a job. No lab replaces this.
- [ ] **Months 6-12: Make something new.** Publish original work: a tool people use, a new detection method, or a responsibly reported flaw.
- [ ] **Year 2: Teach.** Give a talk at a meetup or conference, and mentor one beginner.
- [ ] **Years 2-4: Be trusted.** Lead a serious incident or a whole security design, and have experts ask for your opinion.