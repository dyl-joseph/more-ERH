# Check the odd central covers not covered by the usual simply connected model.
# CTblLib canonical names. Each witness is an inversion-stable class of
# order three that is preserved by multiplication by the central element.
if LoadPackage("CTblLib") <> true then Error("CTblLib needed"); fi;
names := ["3.A6","3.A7","3.G2(3)","3.O7(3)","3^2.U4(3)",
  "3.M22","3.ON","3.J3","3.McL","3.F3+","3.Suz","3.Fi22"];;
for name in names do
  t := CharacterTable(name);;
  sizes := SizesConjugacyClasses(t);;
  orders := OrdersClassRepresentatives(t);;
  inv := PowerMap(t,-1);;
  centers := Filtered([2..Length(sizes)], i -> sizes[i]=1);;
  expected := 2;; if name="3^2.U4(3)" then expected:=8; fi;
  if Length(centers)<>expected then Error("incorrect center for ", name); fi;
  witnesses := [];;
  for z in centers do
    c := First([1..Length(sizes)], i -> orders[i]=3 and inv[i]=i
                          and ClassMultiplicationCoefficient(t,z,i,i)=1);;
    if c=fail then Error("no witness for ",name,": ",z); fi;
    Add(witnesses,c);
  od;
  Print(name," ",centers," -> ",witnesses,"\n");
od;
QUIT;
