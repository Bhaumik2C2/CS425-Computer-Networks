# A2 - DNS Resolver

## Overview

This assignment implements a DNS resolution system in Python that supports iterative and recursive lookup modes. The iterative mode starts with a root server, follows authority-section NS referrals, and uses the system resolver to obtain addresses for referred name servers. The recursive mode uses the system's configured resolver.

## Changes Made

### Error Handling and Debugging Improvements

- **UDP Query Timeout Handling:**  
  In the `send_dns_query` function, a timeout is set using `dns.query.udp(..., timeout=TIMEOUT)`. This ensures that the query does not hang indefinitely if a server is unreachable.
- **Detailed Exception Handling:**  
  Both `send_dns_query` and `extract_next_nameservers` functions now include specific exception blocks for timeouts, NXDOMAIN (non-existent domains), and other generic exceptions. This provides clear, meaningful error messages to aid in debugging.
- **Recursive Lookup Improvements:**  
  The recursive mode first retrieves NS records and then queries for A records.

### Detailed Inline Comments

- Every change made after the TODO comments has been explained with detailed inline comments. This not only documents the purpose of the changes but also aids in understanding the flow and logic of the code.

## How to Run the Code

1. **Install the dependency and navigate to the assignment directory:**

   ```bash
   cd A2
   python3 -m pip install -r requirements.txt
   ```

3. **Run Iterative DNS Resolution:**

   ```bash
   python3 dnsresolver.py iterative example.com
   ```

4. **Run Recursive DNS Resolution:**

   ```bash
   python3 dnsresolver.py recursive example.com
   ```

   Replace `example.com` with any domain you wish to test.

## Testing

Run the deterministic characterization tests. They describe the current
implementation using constructed DNS packets and mocked network calls, so they
do not require Internet access or alter resolver behavior:

```bash
python3 -m unittest discover -s . -p 'test_*.py'
```

### Correctness Testing

- **Basic Functionality:**  
  Tested with known domains such as `google.com` and `example.com` to ensure that both iterative and recursive lookups return the correct A record responses.
- **Error Scenarios:**  
  Tested with non-existent domains (e.g., `nonexistentdomain12345.com`) to verify that the error messages (like NXDOMAIN and timeouts) are handled gracefully.

## Member Contributions

- **Prathamesh Baviskar (220285) (34%):**
  - Completed the iterative DNS lookup and other helper functions.
  - Implemented error handling.
- **Mayank Gupta (220638) (33%):**
  - Completed the recursive DNS resolution function.
- **Ayushmaan Jay Singh (220276) (33%):**
  - Wrote and formatted the README file.

## Sources Referred

- **dnspython Documentation:**  
  [dnspython Docs](https://www.dnspython.org/docs/)
- **Various Blogs and Forums:**  
  Relevant posts on Stack Overflow and technical blogs discussing DNS resolution, UDP communication, and error handling.

## Declaration

I/We hereby declare that this assignment is entirely our own work. No part of this assignment was copied from any external source without proper attribution, and we have not engaged in any form of plagiarism.

## Feedback

- **Overall Experience:**  
  The assignment was challenging and engaging, offering a great opportunity to explore the intricacies of DNS resolution and network programming.
