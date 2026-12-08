from rdflib import Namespace

from apis_core.entities.serializers import E21_PersonCidocSerializer


class E21_PersonPfpTurtleSerializer(E21_PersonCidocSerializer):
    def to_representation(self, instance):
        g = super().to_representation(instance)

        PFP = Namespace("https://pfp-schema.acdh.oeaw.ac.at/#")
        g.namespace_manager.bind("pfp", PFP, replace=True)
        PFPG = Namespace("https://pfp-schema.acdh.oeaw.ac.at/types/gender/#")
        g.namespace_manager.bind("pfpg", PFPG, replace=True)

        match getattr(instance, "gender", None):
            case "male":
                g.add((self.instance_uri, PFP.has_gender, PFPG.male))
            case "female":
                g.add((self.instance_uri, PFP.has_gender, PFPG.female))
            case "non-binary":
                g.add((self.instance_uri, PFP.has_gender, PFPG["non-binary"]))
            case "unknown":
                g.add((self.instance_uri, PFP.has_gender, PFPG.unknown))
            case "non-applicable":
                g.add((self.instance_uri, PFP.has_gender, PFPG["non-applicable"]))
        return g
