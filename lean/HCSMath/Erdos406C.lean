/-
  HCSMath.Erdos406C — finite base-3 checks for Erdős Problem #406,
  n = 696 .. 840 (capacity split, see research/ERDOS406_MEMORY_2026-12-18.md).

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V11):
  - Source: https://erdosproblems.com/406 (checked 2026-12-18)
  - Status of full conjecture: OPEN (2026-12-18).
  - Scope: exact finite classification for 696 ≤ n ≤ 840
    (0, 2, 8 only). Erdős #406 is NOT solved here.
  - Split reason: retained elaboration memory grows with the sum of the
    exponents checked per module (~14 GB for the whole range in one module,
    which exceeds the 16 GB CI runner); this partition keeps every peak low.
-/

import HCSMath.Erdos406B

namespace HCSMath

set_option maxRecDepth 100000
set_option exponentiation.threshold 100000
set_option maxHeartbeats 1000000

/-- n ≤ 696 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_696 :
    ∀ n, n ≤ 696 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 672
  · exact erdos406_le_672 n h
  · have h1 : 673 ≤ n := by omega
    match n with
    | 673 => decide
    | 674 => decide
    | 675 => decide
    | 676 => decide
    | 677 => decide
    | 678 => decide
    | 679 => decide
    | 680 => decide
    | 681 => decide
    | 682 => decide
    | 683 => decide
    | 684 => decide
    | 685 => decide
    | 686 => decide
    | 687 => decide
    | 688 => decide
    | 689 => decide
    | 690 => decide
    | 691 => decide
    | 692 => decide
    | 693 => decide
    | 694 => decide
    | 695 => decide
    | 696 => decide
    | _ + 697 => exfalso; omega

/-- n ≤ 720 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_720 :
    ∀ n, n ≤ 720 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 696
  · exact erdos406_le_696 n h
  · have h1 : 697 ≤ n := by omega
    match n with
    | 697 => decide
    | 698 => decide
    | 699 => decide
    | 700 => decide
    | 701 => decide
    | 702 => decide
    | 703 => decide
    | 704 => decide
    | 705 => decide
    | 706 => decide
    | 707 => decide
    | 708 => decide
    | 709 => decide
    | 710 => decide
    | 711 => decide
    | 712 => decide
    | 713 => decide
    | 714 => decide
    | 715 => decide
    | 716 => decide
    | 717 => decide
    | 718 => decide
    | 719 => decide
    | 720 => decide
    | _ + 721 => exfalso; omega

/-- n ≤ 744 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_744 :
    ∀ n, n ≤ 744 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 720
  · exact erdos406_le_720 n h
  · have h1 : 721 ≤ n := by omega
    match n with
    | 721 => decide
    | 722 => decide
    | 723 => decide
    | 724 => decide
    | 725 => decide
    | 726 => decide
    | 727 => decide
    | 728 => decide
    | 729 => decide
    | 730 => decide
    | 731 => decide
    | 732 => decide
    | 733 => decide
    | 734 => decide
    | 735 => decide
    | 736 => decide
    | 737 => decide
    | 738 => decide
    | 739 => decide
    | 740 => decide
    | 741 => decide
    | 742 => decide
    | 743 => decide
    | 744 => decide
    | _ + 745 => exfalso; omega

/-- n ≤ 768 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_768 :
    ∀ n, n ≤ 768 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 744
  · exact erdos406_le_744 n h
  · have h1 : 745 ≤ n := by omega
    match n with
    | 745 => decide
    | 746 => decide
    | 747 => decide
    | 748 => decide
    | 749 => decide
    | 750 => decide
    | 751 => decide
    | 752 => decide
    | 753 => decide
    | 754 => decide
    | 755 => decide
    | 756 => decide
    | 757 => decide
    | 758 => decide
    | 759 => decide
    | 760 => decide
    | 761 => decide
    | 762 => decide
    | 763 => decide
    | 764 => decide
    | 765 => decide
    | 766 => decide
    | 767 => decide
    | 768 => decide
    | _ + 769 => exfalso; omega

/-- n ≤ 792 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_792 :
    ∀ n, n ≤ 792 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 768
  · exact erdos406_le_768 n h
  · have h1 : 769 ≤ n := by omega
    match n with
    | 769 => decide
    | 770 => decide
    | 771 => decide
    | 772 => decide
    | 773 => decide
    | 774 => decide
    | 775 => decide
    | 776 => decide
    | 777 => decide
    | 778 => decide
    | 779 => decide
    | 780 => decide
    | 781 => decide
    | 782 => decide
    | 783 => decide
    | 784 => decide
    | 785 => decide
    | 786 => decide
    | 787 => decide
    | 788 => decide
    | 789 => decide
    | 790 => decide
    | 791 => decide
    | 792 => decide
    | _ + 793 => exfalso; omega

/-- n ≤ 816 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_816 :
    ∀ n, n ≤ 816 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 792
  · exact erdos406_le_792 n h
  · have h1 : 793 ≤ n := by omega
    match n with
    | 793 => decide
    | 794 => decide
    | 795 => decide
    | 796 => decide
    | 797 => decide
    | 798 => decide
    | 799 => decide
    | 800 => decide
    | 801 => decide
    | 802 => decide
    | 803 => decide
    | 804 => decide
    | 805 => decide
    | 806 => decide
    | 807 => decide
    | 808 => decide
    | 809 => decide
    | 810 => decide
    | 811 => decide
    | 812 => decide
    | 813 => decide
    | 814 => decide
    | 815 => decide
    | 816 => decide
    | _ + 817 => exfalso; omega

/-- n ≤ 840 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_840 :
    ∀ n, n ≤ 840 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 816
  · exact erdos406_le_816 n h
  · have h1 : 817 ≤ n := by omega
    match n with
    | 817 => decide
    | 818 => decide
    | 819 => decide
    | 820 => decide
    | 821 => decide
    | 822 => decide
    | 823 => decide
    | 824 => decide
    | 825 => decide
    | 826 => decide
    | 827 => decide
    | 828 => decide
    | 829 => decide
    | 830 => decide
    | 831 => decide
    | 832 => decide
    | 833 => decide
    | 834 => decide
    | 835 => decide
    | 836 => decide
    | 837 => decide
    | 838 => decide
    | 839 => decide
    | 840 => decide
    | _ + 841 => exfalso; omega

end HCSMath
