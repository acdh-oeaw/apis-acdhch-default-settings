from apis_core.generic.renderers import GenericRDFBaseRenderer


class PfpTTLRenderer(GenericRDFBaseRenderer):
    format = "pfp/turtle"
    media_type = "text/turtle"
    rdflib_format = "turtle"
