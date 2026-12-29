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