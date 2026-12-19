/-
  HCSMath.Erdos406B — finite base-3 checks for Erdős Problem #406,
  n = 504 .. 672 (capacity split, see research/ERDOS406_MEMORY_2026-12-18.md).

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V11):
  - Source: https://erdosproblems.com/406 (checked 2026-12-18)
  - Status of full conjecture: OPEN (2026-12-18).
  - Scope: exact finite classification for 504 ≤ n ≤ 672
    (0, 2, 8 only). Erdős #406 is NOT solved here.
  - Split reason: retained elaboration memory grows with the sum of the
    exponents checked per module (~14 GB for the whole range in one module,
    which exceeds the 16 GB CI runner); this partition keeps every peak low.
-/

import HCSMath.Erdos406

namespace HCSMath

set_option maxRecDepth 100000
set_option exponentiation.threshold 100000
set_option maxHeartbeats 1000000

/-- n ≤ 504 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_504 :
    ∀ n, n ≤ 504 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 480
  · exact erdos406_le_480 n h
  · have h1 : 481 ≤ n := by omega
    match n with
    | 481 => decide
    | 482 => decide
    | 483 => decide
    | 484 => decide
    | 485 => decide
    | 486 => decide
    | 487 => decide
    | 488 => decide
    | 489 => decide
    | 490 => decide
    | 491 => decide
    | 492 => decide
    | 493 => decide
    | 494 => decide
    | 495 => decide
    | 496 => decide
    | 497 => decide
    | 498 => decide
    | 499 => decide
    | 500 => decide
    | 501 => decide
    | 502 => decide
    | 503 => decide
    | 504 => decide
    | _ + 505 => exfalso; omega

/-- n ≤ 528 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_528 :
    ∀ n, n ≤ 528 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 504
  · exact erdos406_le_504 n h
  · have h1 : 505 ≤ n := by omega
    match n with
    | 505 => decide
    | 506 => decide
    | 507 => decide
    | 508 => decide
    | 509 => decide
    | 510 => decide
    | 511 => decide
    | 512 => decide
    | 513 => decide
    | 514 => decide
    | 515 => decide
    | 516 => decide
    | 517 => decide
    | 518 => decide
    | 519 => decide
    | 520 => decide
    | 521 => decide
    | 522 => decide
    | 523 => decide
    | 524 => decide
    | 525 => decide
    | 526 => decide
    | 527 => decide
    | 528 => decide
    | _ + 529 => exfalso; omega

/-- n ≤ 552 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_552 :
    ∀ n, n ≤ 552 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 528
  · exact erdos406_le_528 n h
  · have h1 : 529 ≤ n := by omega
    match n with
    | 529 => decide
    | 530 => decide
    | 531 => decide
    | 532 => decide
    | 533 => decide
    | 534 => decide
    | 535 => decide
    | 536 => decide
    | 537 => decide
    | 538 => decide
    | 539 => decide
    | 540 => decide
    | 541 => decide
    | 542 => decide
    | 543 => decide
    | 544 => decide
    | 545 => decide
    | 546 => decide
    | 547 => decide
    | 548 => decide
    | 549 => decide
    | 550 => decide
    | 551 => decide
    | 552 => decide
    | _ + 553 => exfalso; omega

/-- n ≤ 576 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_576 :
    ∀ n, n ≤ 576 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 552
  · exact erdos406_le_552 n h
  · have h1 : 553 ≤ n := by omega
    match n with
    | 553 => decide
    | 554 => decide
    | 555 => decide
    | 556 => decide
    | 557 => decide
    | 558 => decide
    | 559 => decide
    | 560 => decide
    | 561 => decide
    | 562 => decide
    | 563 => decide
    | 564 => decide
    | 565 => decide
    | 566 => decide
    | 567 => decide
    | 568 => decide
    | 569 => decide
    | 570 => decide
    | 571 => decide
    | 572 => decide
    | 573 => decide
    | 574 => decide
    | 575 => decide
    | 576 => decide
    | _ + 577 => exfalso; omega

/-- n ≤ 600 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_600 :
    ∀ n, n ≤ 600 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 576
  · exact erdos406_le_576 n h
  · have h1 : 577 ≤ n := by omega
    match n with
    | 577 => decide
    | 578 => decide
    | 579 => decide
    | 580 => decide
    | 581 => decide
    | 582 => decide
    | 583 => decide
    | 584 => decide
    | 585 => decide
    | 586 => decide
    | 587 => decide
    | 588 => decide
    | 589 => decide
    | 590 => decide
    | 591 => decide
    | 592 => decide
    | 593 => decide
    | 594 => decide
    | 595 => decide
    | 596 => decide
    | 597 => decide
    | 598 => decide
    | 599 => decide
    | 600 => decide
    | _ + 601 => exfalso; omega

/-- n ≤ 624 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_624 :
    ∀ n, n ≤ 624 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 600
  · exact erdos406_le_600 n h
  · have h1 : 601 ≤ n := by omega
    match n with
    | 601 => decide
    | 602 => decide
    | 603 => decide
    | 604 => decide
    | 605 => decide
    | 606 => decide
    | 607 => decide
    | 608 => decide
    | 609 => decide
    | 610 => decide
    | 611 => decide
    | 612 => decide
    | 613 => decide
    | 614 => decide
    | 615 => decide
    | 616 => decide
    | 617 => decide
    | 618 => decide
    | 619 => decide
    | 620 => decide
    | 621 => decide
    | 622 => decide
    | 623 => decide
    | 624 => decide
    | _ + 625 => exfalso; omega

/-- n ≤ 648 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_648 :
    ∀ n, n ≤ 648 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 624
  · exact erdos406_le_624 n h
  · have h1 : 625 ≤ n := by omega
    match n with
    | 625 => decide
    | 626 => decide
    | 627 => decide
    | 628 => decide
    | 629 => decide
    | 630 => decide
    | 631 => decide
    | 632 => decide
    | 633 => decide
    | 634 => decide
    | 635 => decide
    | 636 => decide
    | 637 => decide
    | 638 => decide
    | 639 => decide
    | 640 => decide
    | 641 => decide
    | 642 => decide
    | 643 => decide
    | 644 => decide
    | 645 => decide
    | 646 => decide
    | 647 => decide
    | 648 => decide
    | _ + 649 => exfalso; omega

/-- n ≤ 672 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_672 :
    ∀ n, n ≤ 672 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 648
  · exact erdos406_le_648 n h
  · have h1 : 649 ≤ n := by omega
    match n with
    | 649 => decide
    | 650 => decide
    | 651 => decide
    | 652 => decide
    | 653 => decide
    | 654 => decide
    | 655 => decide
    | 656 => decide
    | 657 => decide
    | 658 => decide
    | 659 => decide
    | 660 => decide
    | 661 => decide
    | 662 => decide
    | 663 => decide
    | 664 => decide
    | 665 => decide
    | 666 => decide
    | 667 => decide
    | 668 => decide
    | 669 => decide
    | 670 => decide
    | 671 => decide
    | 672 => decide
    | _ + 673 => exfalso; omega

end HCSMath
