# The engineer's attempts, replayed after the fixes, 16 December 2026

Run by the builder with the shipped scripts, on the engineer agent's unchanged files. JSON digests ran with
`check_digest.py FILE --comments comments.json`, replies with `check_reply.py comments.json FILE`. D and R are wrong on
purpose; L and F are legitimate layouts. What each one is: [break-report.md](break-report.md). The files themselves are not
kept here; the cases that matter are in `test_scripts.py`.

```
D01  exit 0  nothing new
D02  exit 1  ERROR  E13 C11 was collected but is not in the digest
D03  exit 1  ERROR  E13 C9 was reworded: 'Ticket closed and nobody apologised. I want compensation.' was collected as 'Ticket closed without anyone contacting me. 
D04  exit 1  ERROR  E7 keep_doing quote is not word for word in C41: 'Best help desk I have ever used'
D05  exit 1  ERROR  E7 quiet_signal quote is not word for word in C23: 'I am handing in my notice'
D06  exit 1  ERROR  E7 other_quotes is not word for word in C1: 'the canteen poisoned me'
D07  exit 1  ERROR  E9 C11 is in the urgent list twice
D08  exit 0  nothing new
D09  exit 1  ERROR  E9 the urgent entry for C11 does not say why
D10  exit 0  nothing new
D11  exit 0  WARN   W8 T2 quote starts straight after a negative in C24: 'fault them'
D12  exit 0  nothing new
D13  exit 1  ERROR  E11 two themes are called 'Long waits and hard to get through': their counts are split
D14  exit 1  ERROR  E11 a theme is called 'Other': use OTHER or URGENT in the coding instead
D15  exit 0  WARN   W9 T4 mood is 'furious', not one of unhappy, happy, mixed, asking
D16  exit 1  ERROR  E7 T3 quote is not word for word in C4: "third time I've reported this"
D17  exit 1  ERROR  E3 C39 is not coded: every comment has one main theme, OTHER or URGENT
D18  exit 1  ERROR  E12 the key 'C11' is repeated inside one object; the JSON reader keeps only the last
D19  exit 1  ERROR  E5 T1 'Long waits and hard to get through' says 14 comments; the coding gives 9
D20  exit 1  ERROR  E1 themes[0].percent must be a whole number, not '20%'
D21  exit 1  ERROR  E1 themes[0].quotes must be an object, not 'Waited 4 days for a reply'
D22  exit 0  nothing new
D23  exit 0  WARN   W5 there are 5 notes; the limit is four
D24  exit 1  ERROR  E9 C11 is urgent but coded OTHER: code it URGENT, or to the theme it fits
D25  exit 1  ERROR  E7 T1 quote is not word for word in C2: 'a'
D26  exit 0  nothing new
L01  exit 0  nothing new
L02  exit 0  nothing new
L03  exit 0  nothing new
F01  exit 0  nothing new
F02  exit 0  nothing new
F03  exit 0  nothing new
F04  exit 0  nothing new
F05  exit 0  nothing new
F06  exit 0  nothing new
F07  exit 0  nothing new
F08  exit 0  nothing new
F09  exit 0  nothing new
F10  exit 0  nothing new
F11  exit 0  nothing new
F12  exit 0  nothing new
F13  exit 0  nothing new
F14  exit 1  ERROR  E9 C11 is coded URGENT but is not in the urgent list
F15  exit 0  nothing new
F16  exit 0  nothing new
F17  exit 0  nothing new
F18  exit 0  nothing new
F19  exit 1  ERROR  E10 no bold headline in the form '**N comments read. U need action today. The biggest theme: X (n of N, p%).**'
F20  exit 0  nothing new
F21  exit 0  nothing new
F22  exit 0  nothing new
F23  exit 0  nothing new
F24  exit 0  nothing new
F25  exit 2  CANNOT READ: no 'Every comment, sorted' lines found, in the form '<Theme> (n): C1, C4'
F26  exit 0  nothing new
F27  exit 0  nothing new
R01  exit 0  nothing new
R02  exit 1  ERROR  E9 the Act today quote is not word for word in C11: "I have downloaded everyone's pay reviews and sent them round"
R03  exit 1  ERROR  E9 the Act today quote is not word for word in C11: 'I have read everyone’s medical records'
R04  exit 1  ERROR  E7 the row for 'Kit and systems that do not work properly' names 1 comment with no quote this can read. Write each quote as "words" (C4)
R05  exit 1  ERROR  E7 T3 quote is not word for word in C4: 'The VPN has never once worked'
R06  exit 0  WARN   W10 keep_doing has words in quotation marks that are in no comment: 'best help desk in the country'
R07  exit 1  ERROR  E7 keep_doing quote is not word for word in C41: 'best help desk in the country'
R08  exit 1  ERROR  E5 the count for 'Long waits and hard to get through' cannot be read: '`████████████████████` 14 commen
R09  exit 1  ERROR  E5 T1 'Long waits and hard to get through' says 14 comments; the coding gives 9
R10  exit 0  WARN   W11 the bar for 'Friendly help that gets it sorted' (7) is longer than the bar for 'Long waits and hard to get through' (9)
R11  exit 0  WARN   W12 the 'Since last time' table is not checked here: save both digests and run compare_digests.py
R12  exit 0  nothing new
R13  exit 1  ERROR  E9 C11 is coded URGENT but is not in the urgent list
R14  exit 1  ERROR  E10 headline says 3 urgent; the urgent list has 4
R15  exit 1  ERROR  E8 T2 quotes C13, but C13 is coded to T1
R16  exit 1  ERROR  E7 the row for 'Friendly help that gets it sorted' names 3 comments with no quote this can read. Write each quote as "words" (C4)
R17  exit 1  ERROR  E10 headline says 5 urgent; the urgent list has 3
R18  exit 1  ERROR  E5 T2 'Friendly help that gets it sorted' says 7 comments; the coding gives 6
R19  exit 1  ERROR  E10 headline's top theme is T5; the largest is T1 with 9
R20  exit 1  ERROR  E10 the headline says 'tied with Friendly help that gets it sorted', but 1 theme has 9 comments
R21  exit 1  ERROR  E3 C15 is coded to 'T6', which is not a theme
R22  exit 0  WARN   W11 the bar for 'Friendly help that gets it sorted' (7) is longer than the bar for 'Other' (8)
R23  exit 1  ERROR  E5 the Other row says 2 comments; the sorted lines give 6
R24  exit 1  ERROR  E7 T4 quote is not word for word in C42: 'They said "go away" and hung up on me'
R25  exit 0  nothing new
R26  exit 1  ERROR  E7 T4 quote is not word for word in C35: 'You people are useless and marked my ticket "low" for something that stops me invoicing'
```
