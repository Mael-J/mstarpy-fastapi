
from fastapi import APIRouter

from app.core.dependencies import MstarSession
from app.services.fund import FundService
from app.services.reporting import FactSheet
from pydantic import BaseModel
from app.routers.response_model import (
    FundListItem,
    FundName,
    FundNAV,
    FundAllocationMapResponse,
    FundAllocationWeightingResponse,
    FundAnalystRatingResponse,
    FundAnalystRatingTopFundsResponse,
    FundAnalystRatingUpDownResponse,
    FundCreditQualityResponse,
    FundCouponRangeResponse,
    FundCostProjectionResponse,
    FundCostIllustrationResponse,
    FundCarbonMetricsResponse,
    FundDistributionResponse,
    FundEquityStyleResponse,
    FundEquityStyleBoxHistoryResponse,
    FundEsgDataResponse,
    FundEsgRiskResponse,
    FundFactorProfileResponse,
    FundFeeLevelResponse,
    FundFeeMifidResponse,
    FundFinancialMetricsResponse,
    FixedIncomeStyleResponse,
    FundDocumentInformationResponse,
    FixedIncomeStyleBoxHistoryResponse,
    FundGraphDataResponse,
    FundHistoricalDataResponse,
    FundHistoricalExpenseResponse,
    FundHistoricalRatingResponse,
    FundInvestmentFeeResponse,
    FundInvestmentLookupResponse,
    FundInvestmentStrategyResponse,
    FundMarketCapitalizationResponse,
    FundMaturityResponse,
    FundDrawDownResponse,
    FundCategoryMedalistResponse,
    FundMetadataResponse,
    FundMorningStarAnalystRatingResponse,
    FundMorningStarOpinionResponse,
    FundMultiLevelFixedIncomeResponse,
    FundOtherFeeResponse,
    FundOwnershipResponse,
    FundParentMedalResponse,
    FundParentMstarRatingResponse,
    FundTrailingReturnResponse,
    FundTaxesResponse,
    FundSustainabilityResponse,
    FundStrategyPreviewResponse,
    FundStarRatingDescResponse,
    FundStarRatingAscFund,
    FundSnapshotResponse,
    FundSectorResponse,
    FundSalesFeesResponse,
    FundRiskScoreResponse,
    FundRiskReturnSummaryResponse,
    FundRiskReturnScatterPlotResponse,
    FundRegionalSectorIncludeCountryResponse,
    FundRegionalSectorResponse,
    FundQuoteResponse,
    FundProxyVotingShareHolderResponse,
    FundProxyVotingManagementResponse,
    FundProductInvolvmentResponse,
    FundPositionResponse,
    FundPerformanceTableResponse,
    FundPeopleResponse,
    FundParentSummaryResponse,
    FundParentRatingRecentChangeResponse,
    FundRiskVolatilityResponse,

)
import datetime

from fastapi import HTTPException, Response
from typing import Literal



response_405 ={
        405: {
            "description": "Method Not Allowed - Morningstar API is momentarily unavailable",
            "content": {
                "application/json": {
                    "example": {
                        "detail": r"Error 405\n            for the api https://www.morningstar.com/api/v2/search. Message : Not Allowed."
                    }
                }
            }
        }
    }


class FundDownloadDocumentRequest(BaseModel):
    code: str
    lang: str = "fr"
    doc_type: str = "PRIIP KID"
    doc_lang: str = "en"




router = APIRouter(
    prefix="/api/fund",
)


@router.get("/fund-list/{code}",
            summary="Get fund list",
            description="Retrieve fund list from Morningstar using the fund code.",
            tags=["Fund List"],
            response_description="Fund list returned by Morningstar",
            response_model = list[FundListItem],
            responses=response_405
            )

async def get_fund_list(
    code: str,
    session: MstarSession,
    language : str = "en-gb",
    pageSize: int = 10,
    page: int = 1,
    ascending: bool = True,
    investment_type: Literal['FE', 'FO'] = 'FO',    
    sortby: str | None = None
):

    try:
                return session.screener_universe(
                            code,
                            language=language,
                            field=["isin", "name"],
                            filters = {"investmentType" : investment_type},
                            pageSize=pageSize, 
                            page=page,
                            sortby=sortby,
                            ascending=ascending,
                )
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-name/{code}",
                        summary="Get fund name",
                        description="Retrieve fund name from Morningstar using the fund code.",
                        tags=["Fund Name"],
                        response_description="Fund name returned by Morningstar",
                        response_model=FundName,
                        responses=response_405
                        )
async def get_fund_name(
    code: str,
    session: MstarSession
):
    service = FundService(session)
    try:
        return service.get_fund_name(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))
    


@router.get("/fund-allocation-map/{code}",
            summary="Get fund allocation map",
            description="Retrieve fund allocation from Morningstar using the fund code.",
            tags=["Fund Allocation Map"],
            response_description="Fund allocation returned by Morningstar",
            response_model=FundAllocationMapResponse,
            responses=response_405
            )
async def get_fund_allocation_map(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_allocation_map(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))


@router.get("/fund-allocation-weighting/{code}",
            summary="Get fund allocation weighting",
            description="Retrieve fund allocation weighting from Morningstar using the fund code.",
            tags=["Fund Allocation Weighting"],
            response_description="Fund allocation weighting returned by Morningstar",
            response_model=FundAllocationWeightingResponse,
            responses=response_405
            )
async def get_fund_allocation_weighting(
    code: str,
    session: MstarSession
):
    service = FundService(session)
    try:
        return service.get_fund_allocation_weighting(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-analyst-rating/{code}",
            summary="Get fund analyst rating",
            description="Retrieve fund analyst rating from Morningstar using the fund code.",
            tags=["Fund Analyst Rating"],
            response_description="Fund analyst rating returned by Morningstar",
            response_model=list[FundAnalystRatingResponse],
            responses=response_405
            )
async def get_fund_analyst_rating(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_analyst_rating(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-analyst-rating-top-funds/{code}",
            summary="Get top funds by analyst rating",
            description="Retrieve top funds by analyst rating from Morningstar.",
            tags=["Fund Analyst Rating Top Funds"],
            response_description="Top funds by analyst rating returned by Morningstar",
            response_model=FundAnalystRatingTopFundsResponse,
            responses=response_405
            )
async def get_fund_analyst_rating_top_funds(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_analyst_rating_top_funds(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-analyst-rating-top-funds-up-down/{code}",
            summary="Get top funds up and down by analyst rating",
            description="Retrieve top funds up and down by analyst rating from Morningstar.",
            tags=["Fund Analyst Rating Top Funds Up Down"],
            response_description="Top funds up and down by analyst rating returned by Morningstar",
            response_model=FundAnalystRatingUpDownResponse,
            responses=response_405
            )
async def get_fund_analyst_rating_top_funds_up_down(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_analyst_rating_top_funds_up_down(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-carbon-metrics/{code}",
            summary="Get fund carbon metrics",
            description="Retrieve fund carbon metrics from Morningstar using the fund code.",
            tags=["Fund Carbon Metrics"],
            response_description="Fund carbon metrics returned by Morningstar",
            response_model=FundCarbonMetricsResponse,
            responses=response_405
            )
async def get_fund_carbon_metrics(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_carbon_metrics(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-cost-illustration/{code}",
            summary="Get fund cost illustration",
            description="Retrieve fund cost illustration from Morningstar using the fund code.",
            tags=["Fund Cost Illustration"],
            response_description="Fund cost illustration returned by Morningstar",
            response_model=FundCostIllustrationResponse,
            responses=response_405
            )
async def get_fund_cost_illustration(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_cost_illustration(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-cost-projection/{code}",
            summary="Get fund cost projection",
            description="Retrieve fund cost projection from Morningstar using the fund code.",
            tags=["Fund Cost Projection"],
            response_description="Fund cost projection returned by Morningstar",
            response_model=FundCostProjectionResponse,
            responses=response_405
            )
async def get_fund_cost_projection(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_cost_projection(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-coupon-range/{code}",
            summary="Get fund coupon range",
            description="Retrieve fund coupon range from Morningstar using the fund code.",
            tags=["Fund Coupon Range"],
            response_model=FundCouponRangeResponse,
            response_description="Fund coupon range returned by Morningstar",
            responses=response_405
            )
async def get_fund_coupon_range(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_coupon_range(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))


@router.get("/fund-credit-quality/{code}",
            summary="Get fund credit quality",
            description="Retrieve fund credit quality from Morningstar using the fund code.",
            tags=["Fund Credit Quality"],
            response_model=FundCreditQualityResponse,
            response_description="Fund credit quality returned by Morningstar",
            responses=response_405
            )
async def get_fund_credit_quality(
    code: str,
    session: MstarSession
):
    service = FundService(session)
    try:
        return service.get_fund_credit_quality(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-distribution/{code}",
            summary="Get fund distribution",
            description="Retrieve fund distribution from Morningstar using the fund code.",
            tags=["Fund Distribution"],
            response_description="Fund distribution returned by Morningstar",
            response_model=FundDistributionResponse,
            responses=response_405
            )
async def get_fund_distribution(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_distribution(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.post("/fund-download-document/",
            summary="Download fund document",
            description="Download a document related to the fund from Morningstar using the fund code.",
            tags=["Fund Download Document"],
            response_description="Fund document downloaded from Morningstar",
            response_class=Response,
            responses={
                        200: {
                            "description": "PDF document successfully downloaded",
                            "content": {
                                "application/pdf": {
                                    "schema": {
                                        "type": "string",
                                        "format": "binary"
                                    }
                                }
                            }
                        },
                        400: {
                            "description": "Bad Request - Document not found",
                            "content": {
                                "application/json": {
                                    "example": {
                                        "detail": r"The selected type of document does not exist for the fund."
                                    }
                                }
                            }
                        }
    }
            )
async def post_fund_download_document(
    doc : FundDownloadDocumentRequest,
    session: MstarSession
):
    service = FundService(session)
    try:
        result = service.get_fund_download_document(doc.code, doc.lang, doc.doc_type, doc.doc_lang)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    if result["status"] == 200:
        content = result["content"]
        filename = result["filename"]
        return Response(
            content=content,
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )
    
    raise HTTPException(
        status_code=result["status"],
        detail=result.get("message", "Unable to download document")
    )

    


@router.get("/fund-equity-style/{code}",
            summary="Get fund equity style",
            description="Retrieve fund equity style from Morningstar using the fund code.",
            tags=["Fund Equity Style"],
            response_description="Fund equity style returned by Morningstar",
            response_model=FundEquityStyleResponse,
            responses=response_405
            )
async def get_fund_equity_style(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_equity_style(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-equity-style-box-history/{code}",
            summary="Get fund equity style box history",
            description="Retrieve fund equity style box history from Morningstar using the fund code.",
            tags=["Fund Equity Style Box History"],
            response_description="Fund equity style box history returned by Morningstar",
            response_model=FundEquityStyleBoxHistoryResponse,
            responses=response_405
            )
async def get_fund_equity_style_box_history(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_equity_style_box_history(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-esg-data/{code}",
            summary="Get fund ESG data",
            description="Retrieve fund ESG data from Morningstar using the fund code.",
            tags=["Fund Esg Data"],
            response_description="Fund ESG data returned by Morningstar",
            response_model=FundEsgDataResponse,
            responses=response_405
            )
async def get_fund_esg_data(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_esg_data(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-esg-risk/{code}",
            summary="Get fund ESG risk",
            description="Retrieve fund ESG risk from Morningstar using the fund code.",
            tags=["Fund Esg Risk"],
            response_description="Fund ESG risk returned by Morningstar",
            response_model=FundEsgRiskResponse,
            responses=response_405
            )
async def get_fund_esg_risk(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_esg_risk(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))
@router.get("/fund-factor-profile/{code}",
            summary="Get fund factor profile",
            description="Retrieve fund factor profile from Morningstar using the fund code.",
            tags=["Fund Factor Profile"],
            response_description="Fund factor profile returned by Morningstar",
            response_model=FundFactorProfileResponse,
            responses=response_405
            )
async def get_fund_factor_profile(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_factor_profile(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-fee-level/{code}",
            summary="Get fund fee level",
            description="Retrieve fund fee level from Morningstar using the fund code.",
            tags=["Fund Fee Level"],
            response_description="Fund fee level returned by Morningstar",
            response_model=FundFeeLevelResponse,
            responses=response_405
            )
async def get_fund_fee_level(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_fee_level(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))


@router.get("/fund-fee-mifid/{code}",
            summary="Get fund fee MIFID",
            description="Retrieve fund fee MIFID from Morningstar using the fund code.",
            tags=["Fund Fee Mifid"],
            response_description="Fund fee MIFID returned by Morningstar",
            response_model=FundFeeMifidResponse,
            responses=response_405
            )
async def get_fund_fee_mifid(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_fee_mifid(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-financial-metrics/{code}",
            summary="Get fund financial metrics",
            description="Retrieve fund financial metrics from Morningstar using the fund code.",
            tags=["Fund Financial Metrics"],
            response_description="Fund financial metrics returned by Morningstar",
            response_model=FundFinancialMetricsResponse,
            responses=response_405
            )
async def get_fund_financial_metrics(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_financial_metrics(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-fixed-income-style/{code}",
            summary="Get fund fixed income style",
            description="Retrieve fund fixed income style from Morningstar using the fund code.",
            tags=["Fund Fixed Income Style"],
            response_description="Fund fixed income style returned by Morningstar",
            response_model=FixedIncomeStyleResponse,
            responses=response_405
            )
async def get_fund_fixed_income_style(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_fixed_income_style(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-fixed-income-style-box-history/{code}",
            summary="Get fund fixed income style box history",
            description="Retrieve fund fixed income style box history from Morningstar using the fund code.",
            tags=["Fund Fixed Income Style Box History"],
            response_description="Fund fixed income style box history returned by Morningstar",
            response_model=FixedIncomeStyleBoxHistoryResponse,
            responses=response_405
            )
async def get_fund_fixed_income_style_box_history(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_fixed_income_style_box_history(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-document-information/{code}",
            summary="Get fund document information",
            description="Retrieve fund document information from Morningstar using the fund code.",
            tags=["Fund Document Information"],
            response_description="Fund document information returned by Morningstar",
            response_model = FundDocumentInformationResponse,
            responses=response_405
            )
async def get_fund_document_information(
    code: str,
    session: MstarSession,
    language: str = "fr"
):
    service = FundService(session)

    try:
        return service.get_fund_document_information(code, language)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-graph-data/{code}",
            summary="Get fund graph data",
            description="Retrieve fund graph data from Morningstar using the fund code.",
            tags=["Fund Graph Data"],
            response_description="Fund graph data returned by Morningstar",
            response_model = FundGraphDataResponse,
            responses=response_405
            )
async def get_fund_graph_data(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_graph_data(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-historical-data/{code}",
            summary="Get fund historical data",
            description="Retrieve fund historical data from Morningstar using the fund code.",
            tags=["Fund Historical Data"],
            response_description="Fund historical data returned by Morningstar",
            response_model = FundHistoricalDataResponse,
            responses=response_405
            )
async def get_fund_historical_data(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_historical_data(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))
@router.get("/fund-historical-expenses/{code}",
            summary="Get fund historical expenses",
            description="Retrieve fund historical expenses from Morningstar using the fund code.",
            tags=["Fund Historical Expenses"],
            response_description="Fund historical expenses returned by Morningstar",
            response_model = FundHistoricalExpenseResponse,
            responses=response_405
            )
async def get_fund_historical_expenses(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_historical_expenses(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-historical-rating/{code}",
            summary="Get fund historical rating",
            description="Retrieve fund historical rating from Morningstar using the fund code.",
            tags=["Fund Historical Rating"],
            response_description="Fund historical rating returned by Morningstar",
            response_model = FundHistoricalRatingResponse,
            responses=response_405
            )
async def get_fund_historical_rating(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_historical_rating(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))



@router.get("/fund-investment-fee/{code}",
            summary="Get fund investment fee",
            description="Retrieve fund investment fee from Morningstar using the fund code.",
            tags=["Fund Investment Fee"],
            response_description="Fund investment fee returned by Morningstar",
            response_model = FundInvestmentFeeResponse,
            responses=response_405
            )
async def get_fund_investment_fee(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_investment_fee(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))


@router.get("/fund-investment-lookup/{code}",
            summary="Get fund investment lookup",
            description="Retrieve fund investment lookup from Morningstar using the fund code.",
            tags=["Fund Investment Lookup"],
            response_description="Fund investment lookup returned by Morningstar",
            response_model = FundInvestmentLookupResponse,
            responses=response_405
            )
async def get_fund_investment_lookup(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_investment_lookup(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-investment-strategy/{code}",
            summary="Get fund investment strategy",
            description="Retrieve fund investment strategy from Morningstar using the fund code.",
            tags=["Fund Investment Strategy"],
            response_description="Fund investment strategy returned by Morningstar",
            response_model = FundInvestmentStrategyResponse,
            responses=response_405
            )
async def get_fund_investment_strategy(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_investment_strategy(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))


@router.get("/fund-market-capitalization/{code}",
            summary="Get fund market capitalization",
            description="Retrieve fund market capitalization from Morningstar using the fund code.",
            tags=["Fund Market Capitalization"],
            response_description="Fund market capitalization returned by Morningstar",
            response_model = FundMarketCapitalizationResponse,
            responses=response_405
            )
async def get_fund_market_capitalization(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_market_capitalization(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-maturity-schedule/{code}",
            summary="Get fund maturity schedule",
            description="Retrieve fund maturity schedule from Morningstar using the fund code.",
            tags=["Fund Maturity Schedule"],
            response_description="Fund maturity schedule returned by Morningstar",
            response_model = FundMaturityResponse,
            responses=response_405
            )
async def get_fund_maturity_schedule(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_maturity_schedule(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-max-draw-down/{code}",
            summary="Get fund max draw down",
            description="Retrieve fund max draw down from Morningstar using the fund code.",
            tags=["Fund Max Draw Down"],
            response_description="Fund max draw down returned by Morningstar",
            response_model = FundDrawDownResponse,
            responses=response_405
            )
async def get_fund_max_draw_down(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_max_draw_down(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-medalist-comparables/{code}",
            summary="Get fund medalist comparables",
            description="Retrieve fund medalist comparables from Morningstar using the fund code.",
            tags=["Fund Medalist Comparables"],
            response_description="Fund medalist comparables returned by Morningstar",
            response_model = FundCategoryMedalistResponse,
            responses=response_405
            )
async def get_fund_medalist_comparables(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_medalist_comparables(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-meta-data/{code}",
            summary="Get fund meta data",
            description="Retrieve fund meta data from Morningstar using the fund code.",
            tags=["Fund Meta Data"],
            response_description="Fund meta data returned by Morningstar",
            response_model = FundMetadataResponse,
            responses=response_405
            )
async def get_fund_meta_data(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_meta_data(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-morningstar-analyst/{code}",
            summary="Get fund Morningstar analyst",
            description="Retrieve fund Morningstar analyst from Morningstar using the fund code.",
            tags=["Fund Morningstar Analyst"],
            response_description="Fund Morningstar analyst returned by Morningstar",
            response_model = FundMorningStarAnalystRatingResponse,
            responses=response_405
            )
async def get_fund_morningstar_analyst(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_morningstar_analyst(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-morningstar-opinion/{code}",
            summary="Get fund Morningstar opinion",
            description="Retrieve fund Morningstar opinion from Morningstar using the fund code.",
            tags=["Fund Morningstar Opinion"],
            response_description="Fund Morningstar opinion returned by Morningstar",
            response_model = FundMorningStarOpinionResponse,
            responses=response_405
            )
async def get_fund_morningstar_opinion(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_morningstar_opinion(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-multi-level-fixed-income-data/{code}",
            summary="Get fund multi level fixed income data",
            description="Retrieve fund multi level fixed income data from Morningstar using the fund code.",
            tags=["Fund Multi Level Fixed Income Data"],
            response_description="Fund multi level fixed income data returned by Morningstar",
            response_model = FundMultiLevelFixedIncomeResponse,
            responses=response_405
            )
async def get_fund_multi_level_fixed_income_data(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_multi_level_fixed_income_data(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-nav/{code}",
            summary="Get fund NAV",
            description="Retrieve fund NAV from Morningstar using the fund code.",
            tags=["Fund Nav"],
            response_description="Fund NAV returned by Morningstar",
            response_model=list[FundNAV],
            responses=response_405
            )
async def get_fund_nav(
    code: str,
    session: MstarSession,
    start_date: str = None,
    end_date:str = None
):
    service = FundService(session)

    if start_date is None:
        start_date = (datetime.datetime.now() - datetime.timedelta(days=30))
    if end_date is None:
        end_date = datetime.datetime.now()
    
    if isinstance(start_date, str):
        start_date = datetime.datetime.strptime(start_date, "%Y-%m-%d")
    if isinstance(end_date, str):
        end_date = datetime.datetime.strptime(end_date, "%Y-%m-%d")

    if start_date > end_date:
        raise ValueError("start_date cannot be later than end_date")


    try:
        return service.get_fund_nav(code, start_date, end_date)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-other-fee/{code}",
            summary="Get fund other fee",
            description="Retrieve fund other fee from Morningstar using the fund code.",
            tags=["Fund Other Fee"],
            response_description="Fund other fee returned by Morningstar",
            response_model=FundOtherFeeResponse,
            responses=response_405
            )
async def get_fund_other_fee(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_other_fee(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-ownership-zone/{code}",
            summary="Get fund ownership zone",
            description="Retrieve fund ownership zone from Morningstar using the fund code.",
            tags=["Fund Ownership Zone"],
            response_description="Fund ownership zone returned by Morningstar",
            response_model=FundOwnershipResponse,
            responses=response_405
            )
async def get_fund_ownership_zone(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_ownership_zone(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-parent-medal/{code}",
            summary="Get fund parent medal",
            description="Retrieve fund parent medal from Morningstar using the fund code.",
            tags=["Fund Parent Medal"],
            response_description="Fund parent medal returned by Morningstar",
            response_model=FundParentMedalResponse,
            responses=response_405
            )
async def get_fund_parent_medal(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_parent_medal(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))
@router.get("/fund-parent-mstar-rating/{code}",
            summary="Get fund parent Morningstar rating",
            description="Retrieve fund parent Morningstar rating from Morningstar using the fund code.",
            tags=["Fund Parent Mstar Rating"],
            response_description="Fund parent Morningstar rating returned by Morningstar",
            response_model=FundParentMstarRatingResponse,
            responses=response_405
            )
async def get_fund_parent_mstar_rating(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_parent_mstar_rating(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))
@router.get("/fund-parent-rating-recent-change/{code}",
            summary="Get fund parent rating recent change",
            description="Retrieve fund parent rating recent change from Morningstar using the fund code.",
            tags=["Fund Parent Rating Recent Change"],
            response_description="Fund parent rating recent change returned by Morningstar",
            response_model=FundParentRatingRecentChangeResponse,
            responses=response_405
            )
async def get_fund_parent_rating_recent_change(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_parent_rating_recent_change(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))
@router.get("/fund-parent-summary/{code}",
            summary="Get fund parent summary",
            description="Retrieve fund parent summary from Morningstar using the fund code.",
            tags=["Fund Parent Summary"],
            response_description="Fund parent summary returned by Morningstar",
            response_model=FundParentSummaryResponse,
            responses=response_405
            )
async def get_fund_parent_summary(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_parent_summary(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))
@router.get("/fund-people/{code}",
            summary="Get fund people",
            description="Retrieve fund people from Morningstar using the fund code.",
            tags=["Fund People"],
            response_description="Fund people returned by Morningstar",
            response_model=FundPeopleResponse,
            responses=response_405
            )
async def get_fund_people(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_people(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-performance-table/{code}",
            summary="Get fund performance table",
            description="Retrieve fund performance table from Morningstar using the fund code.",
            tags=["Fund Performance Table"],
            response_description="Fund performance table returned by Morningstar",
            response_model=FundPerformanceTableResponse,
            responses=response_405
            )
async def get_fund_performance_table(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_performance_table(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))
@router.get("/fund-position/{code}",
            summary="Get fund position",
            description="Retrieve fund position from Morningstar using the fund code.",
            tags=["Fund Position"],
            response_description="Fund position returned by Morningstar",
            response_model=FundPositionResponse,
            responses=response_405
            )
async def get_fund_position(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_position(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-product-involvement/{code}",
            summary="Get fund product involvement",
            description="Retrieve fund product involvement from Morningstar using the fund code.",
            tags=["Fund Product Involvement"],
            response_description="Fund product involvement returned by Morningstar",
            response_model=FundProductInvolvmentResponse,
            responses=response_405
            )
async def get_fund_product_involvement(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_product_involvement(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-proxy-voting-management/{code}",
            summary="Get fund proxy voting management",
            description="Retrieve fund proxy voting management from Morningstar using the fund code.",
            tags=["Fund Proxy Voting Management"],
            response_description="Fund proxy voting management returned by Morningstar",
            response_model=FundProxyVotingManagementResponse,
            responses=response_405
            )
async def get_fund_proxy_voting_management(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_proxy_voting_management(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-proxy-voting-share-holder/{code}",
            summary="Get fund proxy voting share holder",
            description="Retrieve fund proxy voting share holder from Morningstar using the fund code.",
            tags=["Fund Proxy Voting Share Holder"],
            response_description="Fund proxy voting share holder returned by Morningstar",
            response_model=FundProxyVotingShareHolderResponse,
            responses=response_405
            )
async def get_fund_proxy_voting_share_holder(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_proxy_voting_share_holder(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))
@router.get("/fund-quote/{code}",
            summary="Get fund quote",
            description="Retrieve fund quote from Morningstar using the fund code.",
            tags=["Fund Quote"],
            response_description="Fund quote returned by Morningstar",
            response_model=FundQuoteResponse,
            responses=response_405
            )
async def get_fund_quote(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_quote(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-regional-sector/{code}",
            summary="Get fund regional sector",
            description="Retrieve fund regional sector from Morningstar using the fund code.",
            tags=["Fund Regional Sector"],
            response_description="Fund regional sector returned by Morningstar",
            response_model=FundRegionalSectorResponse,
            responses=response_405
            )
async def get_fund_regional_sector(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_regional_sector(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-regional-sector-include-countries/{code}",
            summary="Get fund regional sector including countries",
            description="Retrieve fund regional sector including countries from Morningstar using the fund code.",
            tags=["Fund Regional Sector Include Countries"],
            response_description="Fund regional sector including countries returned by Morningstar",
            response_model=FundRegionalSectorIncludeCountryResponse,
            responses=response_405
            )
async def get_fund_regional_sector_include_countries(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_regional_sector_include_countries(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-risk-return-scatterplot/{code}",
            summary="Get fund risk return scatterplot",
            description="Retrieve fund risk return scatterplot from Morningstar using the fund code.",
            tags=["Fund Risk Return Scatterplot"],
            response_description="Fund risk return scatterplot returned by Morningstar",
            response_model=FundRiskReturnScatterPlotResponse,
            responses=response_405
            )
async def get_fund_risk_return_scatterplot(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_risk_return_scatterplot(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-risk-return-summary/{code}",
            summary="Get fund risk return summary",
            description="Retrieve fund risk return summary from Morningstar using the fund code.",
            tags=["Fund Risk Return Summary"],
            response_description="Fund risk return summary returned by Morningstar",
            response_model=FundRiskReturnSummaryResponse,
            responses=response_405
            )
async def get_fund_risk_return_summary(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_risk_return_summary(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))
@router.get("/fund-risk-score/{code}",
            summary="Get fund risk score",
            description="Retrieve fund risk score from Morningstar using the fund code.",
            tags=["Fund Risk Score"],
            response_description="Fund risk score returned by Morningstar",
            response_model=FundRiskScoreResponse,
            responses=response_405
            )
async def get_fund_risk_score(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_risk_score(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-risk-volatility/{code}",
            summary="Get fund risk volatility",
            description="Retrieve fund risk volatility from Morningstar using the fund code.",
            tags=["Fund Risk Volatility"],
            response_description="Fund risk volatility returned by Morningstar",
            response_model=FundRiskVolatilityResponse,
            responses=response_405
            )
async def get_fund_risk_volatility(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_risk_volatility(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-sales-fees/{code}",
            summary="Get fund sales fees",
            description="Retrieve fund sales fees from Morningstar using the fund code.",
            tags=["Fund Sales Fees"],
            response_description="Fund sales fees returned by Morningstar",
            response_model=FundSalesFeesResponse,
            responses=response_405
            )
async def get_fund_sales_fees(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_sales_fees(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-sector/{code}",
            summary="Get fund sector",
            description="Retrieve fund sector from Morningstar using the fund code.",
            tags=["Fund Sector"],
            response_description="Fund sector returned by Morningstar",
            response_model=FundSectorResponse,
            responses=response_405
            )
async def get_fund_sector(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_sector(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-snapshot/{code}",
            summary="Get fund snapshot",
            description="Retrieve fund snapshot from Morningstar using the fund code.",
            tags=["Fund Snapshot"],
            response_description="Fund snapshot returned by Morningstar",
            response_model=FundSnapshotResponse,
            responses=response_405
            )
async def get_fund_snapshot(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_snapshot(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-star-rating-fund-asc/{code}",
            summary="Get fund star rating fund ascending",
            description="Retrieve fund star rating fund ascending from Morningstar using the fund code.",
            tags=["Fund Star Rating Fund Asc"],
            response_description="Fund star rating fund ascending returned by Morningstar",
            response_model=FundStarRatingAscFund,
            responses=response_405
            )
async def get_fund_star_rating_fund_asc(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_star_rating_fund_asc(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-star-rating-fund-desc/{code}",
            summary="Get fund star rating fund descending",
            description="Retrieve fund star rating fund descending from Morningstar using the fund code.",
            tags=["Fund Star Rating Fund Desc"],
            response_description="Fund star rating fund descending returned by Morningstar",
            response_model=FundStarRatingDescResponse,
            responses=response_405
            )
async def get_fund_star_rating_fund_desc(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_star_rating_fund_desc(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-strategy-preview/{code}",
            summary="Get fund strategy preview",
            description="Retrieve fund strategy preview from Morningstar using the fund code.",
            tags=["Fund Strategy Preview"],
            response_description="Fund strategy preview returned by Morningstar",
            response_model=FundStrategyPreviewResponse,
            responses=response_405
            )
async def get_fund_strategy_preview(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_strategy_preview(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-sustainability/{code}",
            summary="Get fund sustainability",
            description="Retrieve fund sustainability from Morningstar using the fund code.",
            tags=["Fund Sustainability"],
            response_description="Fund sustainability returned by Morningstar",
            response_model=FundSustainabilityResponse,
            responses=response_405
            )
async def get_fund_sustainability(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_sustainability(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-taxes/{code}",
            summary="Get fund taxes",
            description="Retrieve fund taxes from Morningstar using the fund code.",
            tags=["Fund Taxes"],
            response_description="Fund taxes returned by Morningstar",
            response_model=FundTaxesResponse,
            responses=response_405
            )
async def get_fund_taxes(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_taxes(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get("/fund-trailing-return/{code}",
            summary="Get fund trailing return",
            description="Retrieve fund trailing return from Morningstar using the fund code.",
            tags=["Fund Trailing Return"],
            response_description="Fund trailing return returned by Morningstar",
            response_model=FundTrailingReturnResponse,
            responses=response_405
            )
async def get_fund_trailing_return(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    try:
        return service.get_fund_trailing_return(code)
    except Exception as e:
        raise HTTPException(status_code=405, detail=str(e))

@router.get(
    "/factsheet/{code}",
    summary="Get fund fact sheet",
    description="Retrieve fund fact sheet from Morningstar using the fund code.",
    tags=["Fund Fact Sheet"],
    response_class=Response,
    response_description="Fund fact sheet returned by Morningstar (PDF)",
    responses={
        200: {
            "description": "PDF fact sheet",
            "content": {
                "application/pdf": {
                    "schema": {
                        "type": "string",
                        "format": "binary"
                    }
                }
            }
        },
        400: {
                "description": "Bad Request - Document not created",
                "content": {
                    "application/json": {
                        "example": {
                            "detail": r"Unable to create document."
                        }
                    }
                }
            }
    }
)
async def get_fund_fact_sheet(
    code: str,
    session: MstarSession
):

    try:
        fact_sheet = FactSheet(code, session)
        result = fact_sheet.generate_pdf()
    except:
        raise HTTPException(status_code=400, detail="File could not be created")
    if result["status"] == 200:
        content = result["content"]
        filename = result["filename"]
        return Response(
            content=content,
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )
    
    raise HTTPException(
        status_code=result["status"],
        detail=result.get("message", "Unable to create document")
    )

