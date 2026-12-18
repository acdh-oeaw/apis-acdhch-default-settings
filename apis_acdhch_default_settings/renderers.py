from apis_core.generic.renderers import CidocTTLRenderer


class PfpTTLRenderer(CidocTTLRenderer):
    format = "ttl+pfp"
    media_type = "text/turtle+pfp"
    serializer_prefix = "pfp"
