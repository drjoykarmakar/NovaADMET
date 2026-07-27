from admet_api.schemas import BatchPredictionRequest, MoleculeRequest
from admet_api.service import predict_batch

payload = BatchPredictionRequest(endpoint="herg", molecules=[
    MoleculeRequest(compound_id="DEMO-001", smiles="CCOc1ccc2nc(S(N)(=O)=O)sc2c1"),
    MoleculeRequest(compound_id="DEMO-002", smiles="CN1CCC(CC1)Oc2ccc(C#N)cc2"),
])
print(predict_batch(payload).model_dump_json(indent=2))
