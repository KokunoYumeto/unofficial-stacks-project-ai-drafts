# From integration/: gap -q rows/certificates/lib-0224-spectra/large_tables.g
# Requires GAP with the Character Table Library. No archived result file is used.
LoadPackage("ctbllib");
SpectrumSummary := function(name,coreName,required)
    local t,c,fusion,coreCharacters,rows,chi,orders,maps,i,j,ord,mults,
          best,degree,small,rowsKept,spectra,defects;
    t := CharacterTable(name);
    if t=fail then Error("missing table ",name); fi;
    rows := Irr(t);
    if coreName<>fail then
        c := CharacterTable(coreName);
        fusion := GetFusionMap(c,t);
        if fusion=fail then Error("missing stored fusion ",coreName," -> ",name); fi;
        coreCharacters := List(Irr(c),ValuesOfClassFunction);
        rows := Filtered(rows,chi->List(fusion,i->chi[i]) in coreCharacters);
    fi;
    orders := OrdersClassRepresentatives(t);
    maps := [ ];
    for j in [1..Maximum(orders)-1] do maps[j] := PowerMap(t,j); od;
    rowsKept:=0; spectra:=0; best:=1; small:=Size(t); defects:=[];
    for chi in rows do
        degree:=chi[1];
        if degree>1 then
            small:=Minimum(small,degree); rowsKept:=rowsKept+1;
            for i in [1..Length(orders)] do
                if chi[i]*ComplexConjugate(chi[i])<>degree^2 then
                    ord:=orders[i]; spectra:=spectra+1;
                    mults:=List([0..ord-1],j->(degree+Sum([1..ord-1],
                            b->chi[maps[b][i]]*E(ord)^(-j*b)))/ord);
                    if not ForAll(mults,m->IsInt(m) and m>=0) or Sum(mults)<>degree then
                        Error("inconsistent Fourier multiplicities ",name," class ",i);
                    fi;
                    best:=Minimum(best,1-Maximum(mults)/degree);
                    if 1-Maximum(mults)/degree<required then
                        Add(defects,[Position(Irr(t),chi),i,degree,Maximum(mults)]);
                    fi;
                fi;
            od;
        fi;
    od;
    return [rowsKept,spectra,small,best,defects];
end;
SpectraTests := [
 ["2.F4(2)",fail,4/13],["2.F4(2).2","2.F4(2)",4/13],["F4(3)",fail,32/73],
 ["E6(2)",fail,512/1241],["(2^2x3).2E6(2)",fail,8/19],
 ["6.O7(3)",fail,2/9],["6.O7(3).2","6.O7(3)",11/39],["O8-(2)",fail,16/51],
 ["O8-(2).2","O8-(2)",7/34],["2^2.O8+(3)",fail,28/65],["2.O8-(3)",fail,52/123],
 ["2.O9(3)",fail,13/41],["O10+(2)",fail,32/93],["O10+(2).2","O10+(2)",7/31],
 ["O10-(2)",fail,64/187],["O10-(2).2","O10-(2)",5/22],["O12+(2)",fail,128/357],
 ["O12+(2).2","O12+(2)",5/21],["O12-(2)",fail,256/715],["O12-(2).2","O12-(2)",31/130],
 ["6.A7",fail,1/4],["6.A7.2","6.A7",1/4]
];
for spec in SpectraTests do
    summary:=CallFuncList(SpectrumSummary,spec);
    Print(spec[1]," ",summary,"\n");
    if spec[1]="6.A7.2" then
        if summary[5]<>[[3,26,6,5],[4,26,6,5]] then Error("A7 exceptions"); fi;
    elif summary[5]<>[] then Error("bound failure ",spec[1]); fi;
    if not spec[1] in ["6.A7","6.A7.2"] and summary[4]<>spec[3] then Error("sharpness ",spec[1]); fi;
od;
QUIT;
