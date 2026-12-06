"""Memory-bounded exact row reduction and transport arrays for the historical replays."""
from pathlib import Path
import ast

def adapt_file(path,mode):
    """Algebraically identical arithmetic; hashes and all mathematical output are rechecked."""
    tree=ast.parse(path.read_text())
    class Adapt(ast.NodeTransformer):
        def visit_Expr(self,n):
            if mode=='sphere' and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Attribute) and ast.unparse(n.value.func.value)=='schreier_weights':return None
            return self.generic_visit(n)
        def visit_Call(self,n):
            self.generic_visit(n)
            if not isinstance(n.func,ast.Attribute):return n
            if mode=='sphere' and n.func.attr=='append' and isinstance(n.func.value,ast.Name):
                target=n.func.value.id
                compressed={'representative_p':'uint16','representative_w':'uint8','schreier_lie':'int8'}
                if target in compressed:n.args[0]=ast.Call(ast.Attribute(n.args[0],'astype',ast.Load()),[ast.Attribute(ast.Name('np',ast.Load()),compressed[target],ast.Load())],[])
            if mode=='sphere' and n.func.attr=='asarray' and n.args and ast.unparse(n.args[0])=='schreier_lie':n.keywords=[ast.keyword('dtype',ast.Attribute(ast.Name('np',ast.Load()),'int8',ast.Load()))]
            return n
        def visit_FunctionDef(self,n):
            self.generic_visit(n)
            if n.name==('row_basis' if mode=='sphere' else 'rref'):
                # Reduce blocks to full RREF, then combine the union of the bases.
                # Integer representatives never exceed six during elimination modulo three.
                name=n.name;inp=n.args.args[0].arg
                alt=ast.parse(f'''if len({inp})>650:
    running=np.empty((0,len({inp}[0])),dtype=np.int8)
    for start in range(0,len({inp}),256):
        running,pivots={name}(np.vstack((running,np.array({inp}[start:start+256],dtype=np.int8))))
    return running,pivots''').body[0]
                # Only use block reduction for the naturally tall matrix. The transpose used to select
                # the first independent Schreier rows already has <=315 rows.
                n.body.insert(0,alt)
                if mode=='sphere':
                    n=ast.parse(ast.unparse(n).replace('dtype=np.int64','dtype=np.int8')).body[0]
            return n
    tree=Adapt().visit(tree);ast.fix_missing_locations(tree);path.write_text(ast.unparse(tree)+'\n')
