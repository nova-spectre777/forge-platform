import unittest
from forge_planner.models import RepositoryManifest, MigrationTask
from forge_planner.planner import Planner
from forge_planner.dag import validate, DagError

class PlannerTests(unittest.TestCase):
    def test_typescript_and_container_rules(self):
        m=RepositoryManifest("/x", 100, languages={"JavaScript":20}, signals=["migration:typescript-candidate","container:missing-dockerfile"])
        p=Planner().build(m,"Modernize safely")
        ids=[t.id for t in p.tasks]
        self.assertIn("ts-waves", ids); self.assertIn("container", ids)
        self.assertLessEqual(p.risk_score,1)
    def test_cycle_detection(self):
        with self.assertRaises(DagError): validate([MigrationTask("a","a","x",["b"]),MigrationTask("b","b","x",["a"])])
    def test_missing_dep(self):
        with self.assertRaises(DagError): validate([MigrationTask("a","a","x",["nope"])])

if __name__=='__main__': unittest.main()
