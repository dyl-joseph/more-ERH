# Conditional on the restriction of a Heilbronn character to a Sylow
# 2-subgroup being d times the trivial character, this certificate checks
# a positive lower bound on its trivial multiplicity, and a stronger
# prime-by-prime test for it to be d times the trivial character globally.
#
# Character data: T. Breuer, The GAP Character Table Library (CTblLib)
# https://www.math.rwth-aachen.de/~Thomas.Breuer/ctbllib/
# Closure theorem used in the three indicated residual cases:
# R. J. Flores and R. Foote, Strongly closed subgroups of finite groups,
# https://doi.org/10.1016/j.aim.2009.05.005 .
# The weighted bounds are independent of this closure theorem.
# Run with: gap -q -b --quitonbreak real-cm-sporadics.g
if LoadPackage("CTblLib") <> true then
    Error("CTblLib must be installed");
fi;

SimpleNames := AllCharacterTableNames(IsSporadicSimple, true,
                                      IsDuplicateTable, false);;
if Length(SimpleNames) <> 26 then Error("expected 26 sporadic groups"); fi;
SimpleNames := Concatenation(SimpleNames, ["2F4(2)'"]);;

# For g of order 2^a m, g^(2^a) generates the odd part. If its inverse
# is conjugate, a 2-element induces inversion. The cyclic-by-cyclic
# subgroup is monomial. Its 2-elements are in the ordinary kernel,
# so its odd-order commutators act trivially.
OddRealMarks := function(t)
    local ord, square, invert;
    ord := OrdersClassRepresentatives(t);
    square := PowerMap(t, 2);
    invert := PowerMap(t, -1);
    return List([1..Length(ord)], function(i)
        while IsEvenInt(ord[i]) do i := square[i]; od;
        return invert[i] = i;
    end);
end;;

# Rationalize by averaging cyclotomic conjugates. On a cyclic subgroup
# the normalized contribution from primitive j-th roots is mu(j)/phi(j).
# After removing all marked primary components, the minimal possible
# value is at least -1/(p-1), with p the least remaining prime.
MeanBound := function(t)
    local ord, sizes, mark, wt;
    ord := OrdersClassRepresentatives(t);
    sizes := SizesConjugacyClasses(t);
    mark := OddRealMarks(t);
    wt := List([1..Length(ord)], function(i)
        local p, e, bad, factors;
        if mark[i] then return 1; fi;
        factors := FactorsInt(ord[i]);
        bad := [];
        for p in Set(factors) do
            if p > 2 then
                e := p^Length(Filtered(factors, q -> q = p));
                if not mark[PowerMap(t, ord[i]/e, i)] then Add(bad,p); fi;
            fi;
        od;
        if IsEmpty(bad) then return 1; fi;
        return -1/(Minimum(bad)-1);
    end);
    return Sum([1..Length(ord)], i -> sizes[i]*wt[i])/Size(t);
end;;

# If an r-element acts on <x> (x of p-power order) nontrivially mod p,
# its commutator with x generates <x>. A Sylow r-subgroup of the
# preimage lifts the r-subgroup of automorphisms. The subgroup so
# generated is metacyclic. Mark x once every r-element is marked.
PrimeClosure := function(t, extra)
    local ord, primes, mark, prev, good, i, p, a, r;
    ord := OrdersClassRepresentatives(t);
    primes := Set(FactorsInt(Size(t)));
    mark := List(ord,n -> n=1 or
        (IsPrimePowerInt(n) and (IsEvenInt(n) or FactorsInt(n)[1] in extra)));
    repeat
        prev := ShallowCopy(mark);
        good := Filtered(primes, p -> ForAll([1..Length(ord)],
            i -> ord[i]=1 or Set(FactorsInt(ord[i]))<>[p] or mark[i]));
        for i in [1..Length(ord)] do
            if not mark[i] and IsPrimePowerInt(ord[i]) then
                p := FactorsInt(ord[i])[1];
                for a in [2..ord[i]-1] do
                    if Gcd(a,ord[i])=1 and PowerMap(t,a,i)=i
                       and ForAny(good,r -> OrderMod(a mod p,p) mod r=0) then
                        mark[i] := true;
                        break;
                    fi;
                od;
            fi;
        od;
    until mark=prev;
    return Filtered([1..Length(ord)],i -> IsPrimePowerInt(ord[i]) and not mark[i]);
end;;

Bounds := [];;
for name in SimpleNames do
    t := CharacterTable(name);
    lb := MeanBound(t);
    Add(Bounds,lb);
    if lb <= 0 then Error("nonpositive bound for ", name); fi;
    left := PrimeClosure(t,[]);
    if name="McL" then expected := [10,11,13,14];
    elif name="Suz" then expected := [22,23];
    elif name="Th" then expected := [37,38];
    else expected := [];
    fi;
    if left<>expected then Error("unexpected prime classes for ",name); fi;
    if not IsEmpty(left) then
        # The kernel on a Sylow 3-subgroup is strongly closed. It contains
        # order-three elements by the real class check below. For these
        # three (simple group,prime) pairs, a nontrivial proper strongly
        # closed subgroup is excluded by the Flores--Foote classification.
        ord := OrdersClassRepresentatives(t);
        mark := OddRealMarks(t);
        if IsEmpty(Intersection(Positions(ord,3),Positions(mark,true))) then
            Error("missing nontrivial marked 3-class in ",name);
        fi;
        if PrimeClosure(t,[3])<>[] then Error("incomplete closure for ",name); fi;
    fi;
    Print(name,"  lower bound ",lb,"  unmarked before strong closure ",left,"\n");
od;
if Minimum(Bounds)<>16/45 or Bounds[Position(SimpleNames,"McL")]<>16/45
  or Bounds[Position(SimpleNames,"M23")]<>62/165 then
    Error("unexpected exact bounds");
fi;

# These are the nontrivial odd central covers of sporadic simple groups.
# Column 2 is a central generator z of order 3. If C is real, of order 3,
# and z*C=C, x and zx both act trivially on the abelian group <x,z>.
# Hence z acts trivially, and the character descends through the center.
for pair in [["3.F3+",10],["3.Fi22",16],["3.J3",10],["3.M22",7],
             ["3.McL",10],["3.ON",7],["3.Suz",16]] do
    t := CharacterTable(pair[1]);
    i := pair[2];
    ord := OrdersClassRepresentatives(t);
    if SizesConjugacyClasses(t)[2]<>1 or ord[2]<>3 or ord[i]<>3
      or PowerMap(t,-1,i)<>i or ClassMultiplicationCoefficient(t,2,i,i)<>1 then
        Error("invalid central-translation witness for ",pair[1]);
    fi;
    Print(pair[1],"  central translation fixes class ",i,"\n");
od;
Print("PASS: ",Length(SimpleNames)," simple tables; minimum ",Minimum(Bounds),
      "; seven odd central covers. GAP ",GAPInfo.Version,
      ", CTblLib ",PackageInfo("CTblLib")[1].Version,"\n");
QUIT;
