/-
  HCSMath.Erdos406D — finite base-3 checks for Erdős Problem #406,
  n = 864 .. 984 (capacity split, see research/ERDOS406_MEMORY_2026-12-18.md).

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V11):
  - Source: https://erdosproblems.com/406 (checked 2026-12-18)
  - Status of full conjecture: OPEN (2026-12-18).
  - Scope: exact finite classification for 864 ≤ n ≤ 984
    (0, 2, 8 only). Erdős #406 is NOT solved here.
  - Split reason: retained elaboration memory grows with the sum of the
    exponents checked per module (~14 GB for the whole range in one module,
    which exceeds the 16 GB CI runner); this partition keeps every peak low.
-/

import HCSMath.Erdos406C

namespace HCSMath

set_option maxRecDepth 100000
set_option exponentiation.threshold 100000
set_option maxHeartbeats 1000000

/-- n ≤ 864 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_864 :
    ∀ n, n ≤ 864 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 840
  · exact erdos406_le_840 n h
  · have h1 : 841 ≤ n := by omega
    match n with
    | 841 => decide
    | 842 => decide
    | 843 => decide
    | 844 => decide
    | 845 => decide
    | 846 => decide
    | 847 => decide
    | 848 => decide
    | 849 => decide
    | 850 => decide
    | 851 => decide
    | 852 => decide
    | 853 => decide
    | 854 => decide
    | 855 => decide
    | 856 => decide
    | 857 => decide
    | 858 => decide
    | 859 => decide
    | 860 => decide
    | 861 => decide
    | 862 => decide
    | 863 => decide
    | 864 => decide
    | _ + 865 => exfalso; omega

/-- n ≤ 888 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_888 :
    ∀ n, n ≤ 888 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 864
  · exact erdos406_le_864 n h
  · have h1 : 865 ≤ n := by omega
    match n with
    | 865 => decide
    | 866 => decide
    | 867 => decide
    | 868 => decide
    | 869 => decide
    | 870 => decide
    | 871 => decide
    | 872 => decide
    | 873 => decide
    | 874 => decide
    | 875 => decide
    | 876 => decide
    | 877 => decide
    | 878 => decide
    | 879 => decide
    | 880 => decide
    | 881 => decide
    | 882 => decide
    | 883 => decide
    | 884 => decide
    | 885 => decide
    | 886 => decide
    | 887 => decide
    | 888 => decide
    | _ + 889 => exfalso; omega

/-- n ≤ 912 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_912 :
    ∀ n, n ≤ 912 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 888
  · exact erdos406_le_888 n h
  · have h1 : 889 ≤ n := by omega
    match n with
    | 889 => decide
    | 890 => decide
    | 891 => decide
    | 892 => decide
    | 893 => decide
    | 894 => decide
    | 895 => decide
    | 896 => decide
    | 897 => decide
    | 898 => decide
    | 899 => decide
    | 900 => decide
    | 901 => decide
    | 902 => decide
    | 903 => decide
    | 904 => decide
    | 905 => decide
    | 906 => decide
    | 907 => decide
    | 908 => decide
    | 909 => decide
    | 910 => decide
    | 911 => decide
    | 912 => decide
    | _ + 913 => exfalso; omega

/-- n ≤ 936 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_936 :
    ∀ n, n ≤ 936 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 912
  · exact erdos406_le_912 n h
  · have h1 : 913 ≤ n := by omega
    match n with
    | 913 => decide
    | 914 => decide
    | 915 => decide
    | 916 => decide
    | 917 => decide
    | 918 => decide
    | 919 => decide
    | 920 => decide
    | 921 => decide
    | 922 => decide
    | 923 => decide
    | 924 => decide
    | 925 => decide
    | 926 => decide
    | 927 => decide
    | 928 => decide
    | 929 => decide
    | 930 => decide
    | 931 => decide
    | 932 => decide
    | 933 => decide
    | 934 => decide
    | 935 => decide
    | 936 => decide
    | _ + 937 => exfalso; omega

/-- n ≤ 960 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_960 :
    ∀ n, n ≤ 960 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 936
  · exact erdos406_le_936 n h
  · have h1 : 937 ≤ n := by omega
    match n with
    | 937 => decide
    | 938 => decide
    | 939 => decide
    | 940 => decide
    | 941 => decide
    | 942 => decide
    | 943 => decide
    | 944 => decide
    | 945 => decide
    | 946 => decide
    | 947 => decide
    | 948 => decide
    | 949 => decide
    | 950 => decide
    | 951 => decide
    | 952 => decide
    | 953 => decide
    | 954 => decide
    | 955 => decide
    | 956 => decide
    | 957 => decide
    | 958 => decide
    | 959 => decide
    | 960 => decide
    | _ + 961 => exfalso; omega

/-- n ≤ 984 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_984 :
    ∀ n, n ≤ 984 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 960
  · exact erdos406_le_960 n h
  · have h1 : 961 ≤ n := by omega
    match n with
    | 961 => decide
    | 962 => decide
    | 963 => decide
    | 964 => decide
    | 965 => decide
    | 966 => decide
    | 967 => decide
    | 968 => decide
    | 969 => decide
    | 970 => decide
    | 971 => decide
    | 972 => decide
    | 973 => decide
    | 974 => decide
    | 975 => decide
    | 976 => decide
    | 977 => decide
    | 978 => decide
    | 979 => decide
    | 980 => decide
    | 981 => decide
    | 982 => decide
    | 983 => decide
    | 984 => decide
    | _ + 985 => exfalso; omega

end HCSMath
