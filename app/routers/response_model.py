from pydantic import AliasChoices, BaseModel, Field, ConfigDict
from datetime import date, datetime, time
from typing import Literal
from typing import Any

class ResponseBase(BaseModel):
    model_config = ConfigDict(extra="allow")

class FundValue(ResponseBase):
    """Represents the value of a fund returned by Morningstar."""
    performanceID: str
    securityID: str
    isin: str | None = None
    exchange: str | None = None
    exchangeName: str | None = None
    ticker: str | None = None
    investmentType: str
    name: str
    shortName: str | None = None
    hasReport: bool
    isPrimaryListing: bool
    exchangeCountry: str | None = None
    fundServCodes: list[str] | None = None
    baseCurrency: str | None = None


class FundListItem(ResponseBase):
    """Represents an item in the fund list returned by Morningstar."""
    type: str = Field(description="Type of result, e.g. security")
    score: float = Field(description="Morningstar relevance score")
    value: FundValue


class FundName(ResponseBase):
    """Represents the name and identifiers of a fund returned by Morningstar."""
    fund_name: str
    fund_code: str
    fund_isin: str

class FundNAV(ResponseBase):
    """Represents the NAV and total return of a fund on a specific date."""
    nav: float
    totalReturn: float
    date: str


class AllocationDetail(ResponseBase):
    netAllocation: str | None = None
    shortAllocation: str | None = None
    longAllocation: str | None = None
    longAllocationIndex: str | None = None
    longAllocationCategory: str | None = None
    targetAllocation: str | None = None


class DualViewTotal(ResponseBase):
    longVal: float
    shortVal: float
    netVal: float


class DualViewData(ResponseBase):
    performanceId: str

    # Market values
    marketValueStockLong: str | None = None
    marketValueStockShort: str | None = None
    marketValueStockNet: str | None = None

    marketValueBondLong: str | None = None
    marketValueBondShort: str | None = None
    marketValueBondNet: str | None = None

    marketValueCashLong: str | None = None
    marketValueCashShort: str | None = None
    marketValueCashNet: str | None = None

    marketValueDerivativeLong: str | None = None
    marketValueDerivativeShort: str | None = None
    marketValueDerivativeNet: str | None = None

    marketValueFundLong: str | None = None
    marketValueFundShort: str | None = None
    marketValueFundNet: str | None = None

    marketValueOtherLong: str | None = None
    marketValueOtherShort: str | None = None
    marketValueOtherNet: str | None = None

    # Economic exposures
    economicExposureCurrencyLong: str | None = None
    economicExposureCurrencyShort: str | None = None
    economicExposureCurrencyNet: str | None = None

    economicExposureFixedIncomeLong: str | None = None
    economicExposureFixedIncomeShort: str | None = None
    economicExposureFixedIncomeNet: str | None = None

    economicExposureEquityLong: str | None = None
    economicExposureEquityShort: str | None = None
    economicExposureEquityNet: str | None = None

    economicExposureOtherLong: str | None = None
    economicExposureOtherShort: str | None = None
    economicExposureOtherNet: str | None = None

    # Dates
    marketValueAsOf: str | None = None
    economicExposureAsOf: str | None = None
    dualViewAsOf: str | None = None

    # Totals
    marketValueTotal: DualViewTotal | None = None
    economicExposureTotal: DualViewTotal | None = None


class FundAllocationMapResponse(ResponseBase):

    # General information
    assetType: str | None = None
    fundName: str | None = None
    categoryName: str | None = None
    indexName: str | None = None
    countryCode: str | None = None
    securityType: str | None = None

    # Portfolio dates
    portfolioDate: str | None = None
    portfolioDateCategory: str | None = None
    portfolioDateIndex: str | None = None
    portfolioDateGlobal: str | None = None
    portfolioDateCategoryGlobal: str | None = None
    portfolioDateIndexGlobal: str | None = None

    # Asset allocation
    allocationMap: dict[str, AllocationDetail] | None = None
    globalAllocationMap: dict[str, AllocationDetail] | None = None

    # Additional information
    japanAssetAllocation: dict | None = None
    targetDate: str | None = None
    hasRegionalAssetAlloc: bool | None = None

    # Dual view
    dualViewData: DualViewData | None = None

class FundAllocationWeightingResponse(BaseModel):

    portfolioDate: str | None = None
    masterPortfolioId: str | None = None
    largeValue: str | None = None
    largeBlend: str | None = None
    largeGrowth: str | None = None
    middleValue: str | None = None
    middleBlend: str | None = None
    middleGrowth: str | None = None
    smallValue: str | None = None
    smallBlend: str | None = None
    smallGrowth: str | None = None

class FundAnalystRatingResponse(ResponseBase):
    
    rating: str | None = None
    medalistRating: str | None = None
    medalistRatingLabel: str | None = None
    shareClassCount: int | None = None
    percent: float | None = None
    noPremiumChinaFund: bool | None = None


class AnalystRatingFund(ResponseBase):
     
     rating: str | None = None
     medalistRating: str | None = None
     medalistRatingLabel: str | None = None
     disclosureCodes: str | None = None
     calendarYearFlow: int | None = None
     netAsset: int | None = None
     epUsedFor3YearReturn: float | None = None
     trailing3YearReturn: float | None = None
     trailing3YearReturnRank: float | None = None
     fundShareClassId: str | None = None
     name: str | None = None
     returnEndDate: str | None = None
     fundId: str | None = None
     secId: str | None = None
     securityType: str | None = None

class FundAnalystRatingTopFundsResponse(ResponseBase):

    userType: str | None = None
    analystRatingFundList: list[AnalystRatingFund] | None = None
    footerFundFlowDate: str | None = None
    footerReturnDate: str | None = None
    currency: str | None = None
    noPremiumChinaFund: bool | None = None


class FundAnalystRatingUpDownResponse(ResponseBase):

    topAnalystRatingUpDownList: list | None = None
    userType: str | None = None
    currency: str | None = None
    securityType: str | None = None
    name: str | None = None
    secId: str | None = None
    noPremiumChinaFund: bool | None = None

class FundCarbonMetricsResponse(ResponseBase):
    	
    topAnalystRatingUpDownList: list | None = None
    userType: str | None = None
    currency: str | None = None
    securityType: str | None = None
    name: str | None = None
    secId: str | None = None
    noPremiumChinaFund: bool | None = None
    carbonPortfolioCoveragePct: float | None = None
    carbonRiskScore: float | None = None
    carbonRiskScoreCategoryAverage: float | None = None
    carbonRiskScoreCategoryHigh: float | None = None
    carbonRiskScoreCategoryLow: float | None = None
    carbonRiskScoreCategoryAverageDate: str | None = None
    carbonRiskScoreCategoryRankPct: float | None = None
    carbonRiskScoreDate: str | None = None
    categoryDate: str | None = None
    categoryName: str | None = None
    fossilFuelInvolvementPctCategoryAverage: float | None = None
    fossilFuelInvolvementPct: float | None = None
    fossilFuelInvolvementPctCategoryHigh: float | None = None
    fossilFuelInvolvementPctCategoryLow: float | None = None
    isLowCarbon: bool | None = None
    fossilFuelPercentageOfPortfolioCovered: float | None = None
    portfolioCarbonRiskScore: float | None = None
    carbonRiskPercentageOfPortfolioCovered: float | None = None
    isDesignatedLowCarbon: bool | None = None


class CostItem(ResponseBase):
    year: int | None = None
    endNetAsset: float | None = None
    purchase: float | None = None
    ongoing: float | None = None
    redemption: float | None = None
    total: float | None = None
    purchasePer: float | None = None
    ongoingPer: float | None = None
    redemptionPer: float | None = None
    totalPer: float | None = None

class FundCostIllustrationResponse(ResponseBase):
    prospectusDate: str | None = None
    expectedReturn: float | None = None
    initial: float | None = None
    mer: float | None = None
    symbol: str | None = None
    fundExpensesRatio: float | None = None
    totalCostReportingEffectiveDate: str | None = None
    priceTemplate: str | None = None
    baseCurrencyId: str | None = None
    costItems: list[CostItem] | None = None


class FundCostProjectionResponse(ResponseBase):
    initialInvestment: float | None = None
    yearsToCalculate: int | None = None
    growthRatePercent: float | None = None
    returnExcludingFeeAmount: float | None = None
    returnIncludingFeeAmount: float | None = None
    returnFeeReductionAmount: float | None = None
    reducedRateOfReturn: float | None = None
    currency: str | None = None
    ongoingCostsOtherCosts: float | None = None
    incidentalCostsPerformanceFee: float | None = None
    newReturnExcludingFeeAmount: float | None = None
    domicileCountryId: str | None = None
    priceTemplate: str | None = None
    fundSubType: str | None = None

class CouponRange(ResponseBase):
    portfolioDate: str | None = None
    name: str | None = None
    coupon0: float | None = None
    coupon0To2: float | None = None
    coupon2To4: float | None = None
    coupon4To6: float | None = None
    coupon6To8: float | None = None
    coupon8To10: float | None = None
    couponMoreThan10: float | None = None


class FundCouponRangeResponse(ResponseBase):
    fundCouponRange: CouponRange | None = None
    categoryCouponRange: CouponRange | None = None
    benchmarkCouponRange: CouponRange | None = None
    morningstarIndexCouponRange: CouponRange | None = None


class CreditQuality(ResponseBase):
    creditQualityDate: str | None = None
    creditQualityAAA: str | None = None
    creditQualityAA: str | None = None
    creditQualityA: str | None = None
    creditQualityBBB: str | None = None
    creditQualityBB: str | None = None
    creditQualityB: str | None = None
    creditQualityBelowB: str | None = None
    creditQualityNotRated: str | None = None

class FundCreditQualityResponse(ResponseBase):
    fundName: str | None = None
    categoryName: str | None = None
    indexName: str | None = None
    fund: CreditQuality | None = None
    category: CreditQuality | None = None
    index: CreditQuality | None = None


class FundDistribution(ResponseBase):
    distributionDate: str | None = None
    distributionNav: float | None = None
    income: float | None = None
    capGainShortTerm: float | None = None
    capGainLongTerm: float | None = None
    returnOfCapital: float | None = None
    total: float | None = None
    interestIncome: float | None = None
    foreignIncome: float | None = None
    capitalGains: float | None = None
    canadianDividend: float | None = None


class FundDistributionResponse(ResponseBase):


    distribution: list[FundDistribution] | None = None
    baseCurrencyId: str | None = None
    template: str | None = None

class EquityStyle(ResponseBase):

    prospectiveEarningsYield: float | None = None
    prospectiveBookValueYield: float | None = None
    prospectiveRevenueYield: float | None = None
    prospectiveCashFlowYield: float | None = None
    prospectiveDividendYield: float | None = None
    forecasted5YearEarningsGrowth: float | None = None
    forecastedEarningsGrowth: float | None = None
    forecastedBookValueGrowth: float | None = None
    forecastedRevenueGrowth: float | None = None
    forecastedCashFlowGrowth: float | None = None
    portfolioDate: str | None = None
    name: str | None = None
    secId: str | None = None
    currencyId: str | None = None

class FundEquityStyleResponse(ResponseBase):


    portfolioDate: str | None = None
    assetType: str | None = None
    fund: EquityStyle | None = None
    categoryAverage: EquityStyle | None = None
    indexAverage: EquityStyle | None = None

class EquityStyleBoxHistory(ResponseBase):


    year: int | None = None
    portfolioDate: str | None = None
    style: int | None = None
    percentage: float | None = None
    relativeVolatility: float | None = None
    categoryName: str | None = None

class FundEquityStyleBoxHistoryResponse(ResponseBase):

    history: list[EquityStyleBoxHistory] | None = None
    secId: str | None = None
    masterPortfolioId: str | None = None
    asOfDate: str | None = None


class EsgData(ResponseBase):

    sociallyResponsibleFund : str | None = None
    ethicalIssueStrategyFocus: str | None = None
    portfolioDate: str | None = None
    portfolioDateSustainabilityRating: str | None = None
    fundESGScore: float | None = None
    percentAUMCoveredESG: float | None = None
    fundSustainabilityScore: float | None = None
    percentAUMCoveredControversy: float | None = None
    categoryRankDate: str | None = None
    sustainabilityFundQuintile: float | None = None
    sustainabilityPercentCategoryRank: float | None = None
    sustainabilityMandate: str | None = None
    secId: str | None = None
    performanceId: str | None = None
    tradingSymbol: str | None = None
    iSIN: str | None = None
    fundId: str | None = None
    masterPortfolioId: str | None = None
    categoryId: str | None = None
    name: str | None = None
    controversyDeduction: float | None = None
    categoryName: str | None = None
    globalCategoryName: str | None = None
    fundHistoryAvgSustainabilityScore: float | None = None
    historicalSustainabilityScoreGlobalCategoryAverage: float | None = None
    currentSustainabilityScoreGlobalCategoryAverage: float | None = None
    numberofFundsAnalyzedinCategorySustainability: float | None = None
    HistoryAvgSustainabilityPercentCategoryRank: float | None = None
    sustainabilityRatingCorporateContributionPercent: float | None = None
    sustainabilityRatingSovereignContributionPercent: float | None = None
    portfolioSovereignsustainabilityscore: float | None = None
    historicalSovereignSustainabilityScore: float | None = None
    historicalSovereignSustainabilityCategoryAverage: float | None = None
    sovereignSustainabilityRatingPercentOfEligiblePortfolioCovered: float | None = None
    sustainabilityMandateSurveyed: str | None = None


class EsgScoreCalculation(ResponseBase):

    basedPercentAUM: float | None = None
    portfolioESGScore: float | None = None
    portfolioESGScoreCategory: float | None = None
    controversyScore: float | None = None
    controversyScoreCategory: float | None = None
    sustainabilityScore: float | None = None
    sustainabilityScoreCategory: float | None = None
    environmentalScore: float | None = None
    environmentalScoreCategory: float | None = None
    socialScore: float | None = None
    socialScoreCategory: float | None = None
    governanceScore: float | None = None
    governanceScoreCategory: float | None = None
    portfolioDate: str | None = None
    portfolioSustainabilityScore: float | None = None
    portfolioEnvironmentalRiskScore: float | None = None
    portfolioSocialRiskScore: float | None = None
    portfolioGovernanceRiskScore: float | None = None
    portfolioUnallocatedEsgRiskScore: float | None = None
    percentAUMCoveredControversy: float | None = None
    esgFundQuintile: float | None = None
    esgPercentCategoryRank: float | None = None
    controversyFundQuintile: float | None = None
    controversyPercentCategoryRank: float | None = None
    ePercentCategoryRank: float | None = None
    sPercentCategoryRank: float | None = None
    gPercentCategoryRank: float | None = None
    categoryRankDate: str | None = None
    historicalSustainabilityScoreGlobalCategoryAverage: float | None = None
    currentSustainabilityScoreGlobalCategoryAverage: float | None = None
    HistoryAvgSustainabilityPercentCategoryRank: float | None = None
    numberofFundsAnalyzedinCategorySustainability: float | None = None

class SustainabilityIntentionality(ResponseBase):
    investmentId: str | bool | None = None
    eSGIncorporation: str | bool | None = None
    eSGEngagement: str | bool | None = None
    genderDiversity: str | bool | None = None
    lowCarbonFossilFuelFree: str | bool | None = None
    communityDevelopment: str | bool | None = None
    environmental: str | bool | None = None
    otherImpactThemes: str | bool | None = None
    renewableEnergy: str | bool | None = None
    waterFocused: str | bool | None = None
    generalEnvironmentalSector: str | bool | None = None
    sustainableInvestmentOverall: str | bool | None = None
    eSGFundOverall: str | bool | None = None
    impactFundOverall: str | bool | None = None
    environmentalSectorOverall: str | bool | None = None
    createdOn: str | None = None
    lastUpdateDate: str | None = None
    usesNormsBasedScreening: str | bool | None = None
    excludesAbortionStemCells: str | bool | None = None
    excludesAdultEntertainment: str | bool | None = None
    excludesAlcohol: str | bool | None = None
    excludesAnimalTesting: str | bool | None = None
    excludesControversialWeapons: str | bool | None = None
    excludesFurSpecialtyLeather: str | bool | None = None
    excludesGambling: str | bool | None = None
    excludesGMOs: str | bool | None = None
    excludesMilitaryContracting: str | bool | None = None
    excludesNuclear: str | bool | None = None
    excludesPalmOil: str | bool | None = None
    excludesPesticides: str | bool | None = None
    excludesSmallArms: str | bool | None = None
    excludesThermalCoal: str | bool | None = None
    excludesTobacco: str | bool | None = None
    excludesOther: str | bool | None = None
    employsExclusionsOverall: str | bool | None = None

class FundEsgDataResponse(ResponseBase):

    userType: str
    esgData: EsgData
    esgScoreCalculation: EsgScoreCalculation
    esgHoldingsAnalyst: str
    esgScoreDistribution: str
    esgLevelDistribution: str
    sustainabilityIntentionality: SustainabilityIntentionality


class Carbon(ResponseBase):
    carbonPortfolioCoveragePct: str | None = None
    carbonRiskScore: str | None = None
    carbonRiskScoreCategoryAverage: str | None = None
    carbonRiskScoreCategoryHigh: str | None = None
    carbonRiskScoreCategoryLow: str | None = None
    carbonRiskScoreCategoryAverageDate: str | None = None
    carbonRiskScoreCategoryRankPct: str | None = None
    carbonRiskScoreDate: str | None = None
    categoryDate: str | None = None
    categoryName: str | None = None
    fossilFuelInvolvementPctCategoryAverage: str | None = None
    fossilFuelInvolvementPct: str | None = None
    fossilFuelInvolvementPctCategoryHigh: str | None = None
    fossilFuelInvolvementPctCategoryLow: str | None = None
    isLowCarbon: str | None = None
    fossilFuelPercentageOfPortfolioCovered: str | None = None
    portfolioCarbonRiskScore: str | None = None
    carbonRiskPercentageOfPortfolioCovered: str | None = None
    isDesignatedLowCarbon: str | None = None

class FundEsgRiskResponse(ResponseBase):
    sustainabilityFundQuintile: int | None = None
    fundHistoryAvgSustainabilityScore: float | None = None
    fundSustainabilityScore: float | None = None
    historicalSustainabilityScoreGlobalCategoryAverage: float | None = None
    historicalSovereignSustainabilityScore: float | None = None
    portfolioSovereignSustainabilityScore: float | None = None
    historicalSovereignSustainabilityCategoryAverage: float | None = None
    percentAUMCoveredESG: float | None = None
    sovereignSustainabilityRatingPercentOfEligiblePortfolioCovered: float | None = None
    globalCategoryName: str | None = None
    categoryRankDate: str | None = None
    portfolioDateSustainabilityRating: str | None = None
    categoryId: str | None = None
    portfolioDate: str | None = None
    carbon: Carbon | None = None


class HistoricalRange(ResponseBase):
    year: str
    min: float
    max: float

class UniqueFactor(ResponseBase):
    categoryAvg: float
    indexAvg: float
    percentile: float
    historicRange: list[HistoricalRange]

class Factor(ResponseBase):

    style: UniqueFactor
    yield_: UniqueFactor = Field(alias="yield")
    quality: UniqueFactor
    momentum: UniqueFactor
    volatility: UniqueFactor
    liquidity: UniqueFactor
    carry: UniqueFactor
    size: UniqueFactor


class FundFactorProfileResponse(ResponseBase):
    secId: str
    name: str
    categoryId: str
    categoryName: str
    indexId: str
    indexName: str
    indexEffectiveDate: str
    categoryEffectiveDate: str
    ticker: str
    id: str
    effectiveDate: str
    endDate: str
    factors: Factor


class FundFeeLevelResponse(ResponseBase):
    morningstarFeeLevelRankDate: str | None = None
    morningstarFeeLevelGroup: str | None = None
    name: str | None = None
    morningstarFeeLevel: int | None = None
    morningstarFeeLevelPercentileRank: int | None = None
    morningstarFeeLevelGroupSize: int | None = None
    median: float | None = None
    morningstarFeeLevelGroupStartingDistribution: float | None = None
    morningstarFeeLevelGroup1stBreakpointDistribution: float | None = None
    morningstarFeeLevelGroup2ndBreakpointDistribution: float | None = None
    morningstarFeeLevelGroup3rdBreakpointDistribution: float | None = None
    morningstarFeeLevelGroup4thBreakpointDistribution: float | None = None
    morningstarFeeLevelGroupEndBreakpointDistribution: float | None = None
    fundFee: float | None = None
    reportDate: str | None = None
    peerMedian: float | None = None
    fundIndex: str | None = None
    prospectusExpenseRatio: float | None = None
    adjustedProspectusExpenseRatio: float | None = None
    icrFund: float | None = None
    priceTemplate: str | None = None
    morningstarTotalCostRatioPDS: float | None = None
    domicileCountryId: str | None = None
    ongoingCostsOtherCosts: float | None = None
    ongoingCostChargeDate: str | None = None
    fundSubType: str | None = None
    PRIIPSKIDOngoingCostsOtherCosts: float | None = None
    PRIIPSKIDOngoingCostsOtherCostsDate: str | None = None


class Mifid(ResponseBase):
    SummaryRiskIndicator: int | None = None
    SummaryRiskIndicatorDate: str | None = None
    PerformanceFeeEstimated: float | None = None
    PerformanceFeeEstimatedDate: str | None = None
    TransactionFeeActual: float | None = None
    TransactionFeeActualDate: str | None = None
    TransactionFeeEstimated: float | None = None
    TransactionFeeEstimatedDate: str | None = None
    PerformanceFeeActual: float | None = None
    PerformanceFeeActualDate: str | None = None
    OngoingCostEstimated: float | None = None
    OngoingCostEstimatedDate: str | None = None
    OngoingCostActual: float | None = None
    OngoingCostActualDate: str | None = None
    ManagementFeeExDistFeeActual: float | None = None
    ManagementFeeExDistFeeActualDate: str | None = None
    ManagementFeeExDistFeeEstimate: float | None = None
    ManagementFeeExDistFeeEstimateDate: str | None = None
    InvestorTypeRetail: str | None = None
    InvestorTypeProfessional: str | None = None
    InvestorTypeEligibleCounterparty: str | None = None
    ExpertiseBasic: str | None = None
    ExpertiseInformed: str | None = None
    ExpertiseAdvanced: str | None = None
    DistributionExecutionOnly: str | None = None
    DistributionInvestmentAdvice: str | None = None
    DistributionPortfolioManagement: str | None = None
    DistExecAppTestNonAdv: str | None = None
    CapitalLossNone: str | None = None
    CapitalLossLimited: str | None = None
    CapitalLossNoGuarantee: str | None = None
    CapitalLossBeyondInitial: str | None = None
    ReturnProfilePreservation: str | None = None
    ReturnProfileGrowth: str | None = None
    ReturnProfileIncome: str | None = None
    ReturnProfileHedging: str | None = None
    ReturnProfileOptionOrLeveraged: str | None = None
    ReturnProfileOther: str | None = None
    LeverageProduct: str | None = None
    ComplexProduct: str | None = None
    MIFIDInstrumentType: str | None = None
    ExpertiseExpertInvestorGermany: str | None = None
    RecommendedHoldingPeriod: str | None = None
    EMTValueAssessmentReviewDateUK: str | None = None
    EMTFurtherInformationOnValueForMoneyUK: str | None = None
    EMTEffectiveDate: str | None = None
    EMTDataReportingValueForMoneyUK: bool | None = None
    EMTIsAssessmentOfValueRequiredUnderCOLLUK: bool | None = None
    EMTOtherReviewRelatedToValueAndOrChangesCodeUK: str | None = None
    EMTValueAssessmentReviewNextDateUK: str | None = None
    EMTValueAssessmentReviewNextDateUK: str | None = None

class CollectedSRRI(ResponseBase):

    Date: str | None = None
    Rank: int | None = None

class KID(ResponseBase):
    SRI: int | None = None

class FundFeeMifidResponse(ResponseBase):
    dbgtime: str | None = None
    Id: str | None = None
    Name: str | None = None
    mifid: Mifid | None = Field(
        default=None,
        alias="Mifid"
    )
    collected_srri: CollectedSRRI | None = Field(
        default=None,
        alias="CollectedSRRI"
    )
    Kid: KID | None = Field(alias="KID", default=None)


class FinancialMetric(ResponseBase):
    masterPortfolioId: str | None = None
    portfolioDate: str | None = None
    wideMoatPercentage: str | None = None
    narrowMoatPercentage: str | None = None
    noMoatPercentage: str | None = None
    financialHealthGradeType: str | None = None
    profitabilityGradeType: str | None = None
    growthGradeType: str | None = None
    roic: str | None = None
    cashReturn: str | None = None
    freeCashFlowYield: str | None = None
    debtToCapital: str | None = None
    securityName: str | None = None


class FundFinancialMetricsResponse(ResponseBase):
    userType: str | None = None
    fund: FinancialMetric | None = None
    category: FinancialMetric | None = None
    index: FinancialMetric | None = None


class FixedIncomeStyle(ResponseBase):
    secId: str | None = None
    secName: str | None = None
    portfolioDate: str | None = None
    avgEffectiveDuration: float | None = None
    modifiedDuration: float | None = None
    avgEffectiveMaturity: float | None = None
    avgCreditQualityName: str | None = None
    surveyedAverageSurveyedCreditRating: str | None = None
    calculatedAverageCreditRating: str | None = None
    avgCreditQualityDate: str | None = None
    avgCoupon: float | None = None
    avgPrice: float | None = None
    yieldToMaturity: float | None = None

class FixedIncomeStyleResponse(ResponseBase):
    isCan: bool | None = None
    portfolioDate: str | None = None
    assetType: str | None = None
    fixedIncStyleBox: str | None = None
    fund: FixedIncomeStyle | None = None
    categoryAverage: FixedIncomeStyle | None = None

class FixedIncomeStyleBoxHistory(ResponseBase):
    year: int | None = None
    portfolioDate: str | None = None
    style: str | None = None
    percentage: float | None = None
    relativeVolatility: float | None = None
    categoryName: str | None = None

class FixedIncomeStyleBoxHistoryResponse(ResponseBase):
    history: list[FixedIncomeStyleBoxHistory] | None = None
    secId: str | None = None
    masterPortfolioId: str | None = None
    asOfDate: str | None = None


class FundGraphData(ResponseBase):
    yr: int | None = None
    naQ1: float | None = None
    naQ2: float | None = None
    naQ3: float | None = None
    naQ4: float | None = None
    naYr: float | None = None
    nfQ1: float | None = None
    nfQ2: float | None = None
    nfQ3: float | None = None
    nfQ4: float | None = None
    nfYr: float | None = None
    numFund: int | None = None
    industryMarketShare: float | None = None
    growthRate: float | None = None
    nfMagnitude: str | None = None
    naMagnitude: str | None = None

class FundGraphDataResponse(ResponseBase):
    startYear: int | None = None
    latestDate: str | None = None
    endYear: int | None = None
    secId: str | None = None
    currency: str | None = None
    data: list[FundGraphData] | None = None


class DataPoint(ResponseBase):
    date: datetime | str | None = None
    value: float | None = None


class GraphData(ResponseBase):
    fundNav: list[DataPoint] | None = Field(
        default=None,
        validation_alias=AliasChoices("fundNav", "fund"),
    )
    index: list[DataPoint] | None = None
    categoryNav: list[DataPoint] | None = Field(
        default=None,
        validation_alias=AliasChoices("categoryNav", "category"),
    )
    fundPrice: list[DataPoint] | None = None




class ManagerChange(ResponseBase):
    date: datetime | None = None
    value: str | None = None


class Growth10KReturnData(ResponseBase):
    label: str | None = None
    endDate: datetime | None = None
    datum: list[str | None] | None = None
    epFlag: list[bool] | None = None


class PerformanceTable(ResponseBase):
    columnDefs: list[str] | None = None
    growth10KReturnData: list[Growth10KReturnData] | None = None


class CurrentValue(ResponseBase):
    type: str | None = None
    name: str | None = None
    baseCurrency: str | None = None
    currentValue: float | None = None
    currentSymbol: str | None = None


class FundHistoricalDataResponse(ResponseBase):
    userType: str | None = None
    baseCurrency: str | None = None
    asOfDate: datetime | None = None
    startDate: datetime | None = None

    categoryName: str | None = None
    indexName: str | None = None

    graphData: GraphData | None = None
    fundFlowData: list[DataPoint] | None = None
    managerChange: list[ManagerChange] | None = None

    table: PerformanceTable | None = None
    currentValues: list[CurrentValue] | None = None

    instrumentId: str | None = None
    fundFlowQuarterlyData: list[DataPoint] | None = None

    isLimitAgeData: bool | None = None
    cur: str | None = None
    isUKCefAvailable: bool | None = None
    template: str | None = None


class FundExpenseHistoryList(ResponseBase):
    annualReportDate: datetime
    netExpenseRatio: float | None = None
    managementExpenseRatio: float | None = None

class FeeLevelMedianList(ResponseBase) :
    date: str | None = None
    median: float | None = None


class CategoryExpenseAverageList(ResponseBase):
      year: str | None = None
      categoryExpenseRatio: float | None = None
      categoryManagementExpenseRatio: float | None = None

class FundHistoricalExpenseResponse(ResponseBase):
    feeLevelComparisonGroup: str
    currentYear: str
    fundExpenseHistoryList: list[FundExpenseHistoryList]
    feeLevelMedianList: list[FeeLevelMedianList]
    categoryExpenseAverageList: list[CategoryExpenseAverageList]


class FundHistoricalRating(ResponseBase):

    date: date

    overallRating: str | None = None
    overallRatingType: str | None = None

    peoplePillarScore: str | None = None
    peoplePillarScoreType: str | None = None

    processPillarScore: str | None = None
    processPillarScoreType: str | None = None

    parentPillarScore: str | None = None
    parentPillarScoreType: str | None = None

    pricePillarScore: str | None = None

    disclosureCodes: str | None = None

    overallDataAvailablityPercentage: str | None = None
    overallRatingAnalystPercetage: str | None = None

    notePublished: Literal["Y", "N"] | None = None
    analysisPublished: Literal["Y", "N"] | None = None

    analysisPublishedDate: datetime | None = None


class FundHistoricalRatingResponse(BaseModel):
    model_config = ConfigDict(extra="allow")

    medalistStartDate: date | None = None
    ticker: str | None = None
    userType: str | None = None

    years: dict[str, list[FundHistoricalRating]]


class ActualInvestmentFee(ResponseBase):
    kiidOngoingCharge: float | None = None
    kiidOngoingChargeDate: datetime | None = None
    ongoingCost: float | None = None
    performanceFee: float | None = None
    managementFee: float | None = None
    transactionFee: float | None = None
    distributionFee: float | None = None

class EstimatedInvestmentFee(ResponseBase):
    ongoingCost: float | None = None
    performanceFee: float | None = None
    managementFee: float | None = None
    transactionFee: float | None = None
    distributionFee: float | None = None

class FundInvestmentFeeResponse(ResponseBase):
    domicileCountryId: str
    priceTemplate: str
    actualInvestmentFees: ActualInvestmentFee
    estimatedInvestmentFees: EstimatedInvestmentFee



# =========================
# Currency
# =========================

class Currency(ResponseBase):
    Id: str | None = None


# =========================
# Fund Net Asset Values
# =========================

class FundNetAssetValue(ResponseBase):
    CurrencyId: str | None = None
    DayEndDate: datetime | None = None
    DayEndValue: float | None = None
    MonthEndDate: datetime | None = None
    MonthEndValue: float | None = None


# =========================
# ESG - Sustainability
# =========================

class SustainabilityRating(ResponseBase):
    Date: datetime | None = None
    SustainabilityFundQuintile: int | None = None
    SustainabilityFundQuintileDesc: str | None = None


# =========================
# ESG - Carbon Score
# =========================

class CarbonScore(ResponseBase):
    Date: datetime | None = None
    LowCarbonDesignation: str | None = None
    CarbonRiskClassification: str | None = None

    CarbonRiskScore: float | None = None
    CarbonExposureScore: float | None = None
    CarbonManagementScore: float | None = None
    CarbonOperationsRisk: float | None = None
    CarbonProductsAndServicesRisk: float | None = None
    StrandedAssetsRisk: float | None = None

    PercentOfAUMWithNegligibleCarbonRisk: float | None = None
    PercentOfAUMWithLowCarbonRisk: float | None = None
    PercentOfAUMWithMediumCarbonRisk: float | None = None
    PercentOfAUMWithHighCarbonRisk: float | None = None
    PercentOfAUMWithSevereCarbonRisk: float | None = None

    OilSandsExtractionInvolvement: float | None = None
    ArcticOilAndGasExplorationInvolvement: float | None = None
    FossilFuelInvolvement: float | None = None
    CarbonSolutionsInvolvement: float | None = None
    ThermalCoalPowerGenerationInvolvement: float | None = None
    ThermalCoalExtractionInvolvement: float | None = None
    OilAndGasGenerationInvolvement: float | None = None
    OilAndGasProductionInvolvement: float | None = None
    OilAndGasProductsAndServiceInvolvement: float | None = None

    HistoricCarbonRiskScore: float | None = None


# =========================
# ESG - Product Involvement
# =========================

class ProductInvolvement(ResponseBase):
    Date: datetime | None = None

    AbortiveContraceptivesStemCell: float | None = None
    AdultEntertainment: float | None = None
    Alcohol: float | None = None
    AnimalTesting: float | None = None
    ControversialWeapons: float | None = None
    FurAndSpecialtyLeather: float | None = None
    Gambling: float | None = None
    GMO: float | None = None
    MilitaryContracting: float | None = None
    Nuclear: float | None = None
    PalmOil: float | None = None
    Pesticides: float | None = None
    SmallArms: float | None = None
    ThermalCoal: float | None = None
    Tobacco: float | None = None


# =========================
# ESG - Rating and Score
# =========================

class RatingAndScore(ResponseBase):
    Date: datetime | None = None
    SustainabilityRatingDate: datetime | None = None

    SustainabilityRating: int | None = None
    SustainabilityScore: float | None = None
    SustainabilityPercentRank: int | None = None
    SustainabilityAbsoluteRank: int | None = None
    HistoricalSustainabilityScore: float | None = None

    EnvironmentalScore: float | None = None
    SocialScore: float | None = None
    GovernanceScore: float | None = None

    PercentAUMCoveredESG: float | None = None
    NumberOfSecuritiesScoredESG: int | None = None

    PercentAUMCoveredControversy: float | None = None
    NumberOfSecuritiesScoredControversy: int | None = None
    NumberOfSecuritiesNotScoredControversy: int | None = None

    PercentAUMWithLow: float | None = None
    PercentAUMWithBelowAverage: float | None = None
    PercentAUMWithAverage: float | None = None
    PercentAUMWithAboveAverage: float | None = None
    PercentAUMWithHigh: float | None = None


# =========================
# ESG - Sustainable Investment
# =========================

class SustainableInvestment(ResponseBase):
    Overall: str | None = None
    Date: date | None = None

    GeneralESGInvestment: str | None = None
    InvolvedInHealthyEcosystems: str | None = None
    InvolvedInHumanDevelopment: str | None = None
    InvolvedInResourceSecurity: str | None = None
    InvolvedInBasicNeeds: str | None = None


# =========================
# ESG - Exclusions
# =========================

class EmploysExclusions(ResponseBase):
    Overall: str | None = None
    UsesNormsBasedScreening: str | None = None

    ExcludesAbortionStemCells: str | None = None
    ExcludesAdultEntertainment: str | None = None
    ExcludesAlcohol: str | None = None
    ExcludesAnimalTesting: str | None = None
    ExcludesControversialWeapons: str | None = None
    ExcludesFurSpecialtyLeather: str | None = None
    ExcludesGambling: str | None = None
    ExcludesGMOs: str | None = None
    ExcludesMilitaryContracting: str | None = None
    ExcludesNuclear: str | None = None
    ExcludesPalmOil: str | None = None
    ExcludesPesticides: str | None = None
    ExcludesSmallArms: str | None = None
    ExcludesThermalCoal: str | None = None
    ExcludesTobacco: str | None = None
    ExcludesOther: str | None = None
    ExcludesFossilFuel: str | None = None


# =========================
# ESG
# =========================

class ESG(ResponseBase):
    SustainabilityDate: datetime | None = None
    SustainabilityRank: int | None = None

    EnvironmentalScore: float | None = None
    SocialScore: float | None = None
    GovernanceScore: float | None = None
    RawSustainabilityScore: float | None = None
    AUMCoverage: float | None = None

    SustainabilityRating: SustainabilityRating
    CarbonScore: CarbonScore
    ProductInvolvement: ProductInvolvement
    RatingAndScore: RatingAndScore 
    SustainableInvestment: SustainableInvestment 
    EmploysExclusions: EmploysExclusions


# =========================
# Risk and Rating
# =========================

class RiskAndRating(ResponseBase):
    Date: datetime | None = None
    TimePeriod: str | None = None
    RatingValue: int | None = None


# =========================
# Last Price
# =========================

class LastPrice(ResponseBase):
    Date: datetime | None = None
    MarketDate: date | None = None
    MarketTime: time | None = None
    MarketTimeZone: str | None = None

    Value: float | None = None
    Currency: Currency


# =========================
# Benchmark
# =========================

class Benchmark(ResponseBase):
    Id: str | None = None
    GlobalAssetClassId: str | None = None
    Type: str | None = None
    Name: str | None = None


class FundBenchmark(ResponseBase):
    Id: str | None = None
    Name: str | None = None
    Weighting: float | None = None


# =========================
# Research - Medalist Rating
# =========================

class OverallRating(ResponseBase):
    Date: date | None = None
    AnalystDrivenPercentage: float | None = None
    RatingNumber: int | None = None
    RatingText: str | None = None


class MedalistRating(ResponseBase):
    OverallRating: OverallRating


class Research(ResponseBase):
    MedalistRating: MedalistRating


# =========================
# Main Fund Response
# =========================

class FundInvestmentLookupResponse(ResponseBase):
    dbgtime: str | None = None

    Id: str | None = None
    InceptionDate: datetime | None = None
    Isin: str | None = None

    InvestmentType: str | None = None
    HoldingType: str | None = None
    Type: str | None = None

    Name: str | None = None
    LegalName: str | None = None

    FundNetAssetValues: list[FundNetAssetValue] | None = None

    ESG: ESG

    Domicile: str | None = None
    RealtimeId: str | None = None

    Currency: Currency

    RiskAndRating: list[RiskAndRating] | None = None

    LastPrice: LastPrice

    Benchmark: list[Benchmark] | None = None
    FundBenchmark: list[FundBenchmark] | None = None

    Research: Research



# =========================
# Data Point Properties
# =========================

class PropertyValue(ResponseBase):
    value: Any = None


class DocumentDataPoint(ResponseBase):
    field: str
    name: str | None = None
    label: str | None = None

    variation: str | None = None
    secondaryText: str | None = None

    type: str | None = None
    unit: str | None = None

    defaultWidth: int | None = None
    minWidth: int | None = None
    displayWeight: int | None = None
    defaultSort: str | None = None

    isArray: bool | None = None

    value: Any = None
    values: list[PropertyValue] | None = None

    displayAs: str | None = None
    sortAs: str | None = None

    properties: dict[str, PropertyValue] | None = None

    locked: bool | None = None


# =========================
# Page Metadata
# =========================

class PageMeta(ResponseBase):
    allowedMarketIDs: list[str] = Field(default_factory=list)
    identifier: str | None = None
    unlocked: bool | None = None


# =========================
# Fund Page
# =========================

class FundPage(ResponseBase):
    securityID: str | None = None
    performanceID: str | None = None
    fundID: str | None = None
    masterPortfolioID: str | None = None

    universe: str | None = None

    allowedMarketIDs: list[str] = Field(default_factory=list)
    identifier: str | None = None
    countriesOfSale: list[str] = Field(default_factory=list)

    domicile: str | None = None
    investmentType: str | None = None
    isin: str | None = None

    name: str | None = None
    baseCurrency: str | None = None

    isActive: bool | None = None
    fundStarRating: int | None = None
    medalistRating: str | None = None
    isLocked: bool | None = None

    dataPoints: dict[str, DocumentDataPoint] = Field(default_factory=dict)

    fundStarRatingDate: date | None = None

    meta: PageMeta | None = None


# =========================
# Advertisement
# =========================

class AdsPayload(ResponseBase):
    fundcat: str | None = None
    familyid: str | None = None
    brandingNameID: str | None = None
    sustainabilityRating: int | None = None
    sector: str | None = None


class AdsComponent(ResponseBase):
    status: int | None = None
    payload: AdsPayload | None = None


# =========================
# Documents
# =========================

class FundDocument(ResponseBase):
    effectiveDate: date | None = None
    postedDate: date | None = None

    mimeType: str | None = None

    languages: list[str] = Field(default_factory=list)
    markets: list[str] = Field(default_factory=list)


class DocumentCategory(ResponseBase):
    id: str | None = None
    name: str | None = None
    categoryID: str | None = None

    documents: list[FundDocument] = Field(default_factory=list)

    mimeType: str | None = None


class DocumentsComponent(ResponseBase):
    status: int | None = None
    payload: list[DocumentCategory] = Field(default_factory=list)


# =========================
# Components
# =========================

class FundComponents(ResponseBase):
    ads: AdsComponent | None = None
    documents: DocumentsComponent | None = None


# =========================
# Main Response
# =========================

class FundDocumentInformationResponse(ResponseBase):
    page: FundPage
    components: FundComponents


    	
class FundInvestmentStrategyResponse(ResponseBase):
    investmentStrategy: str | None = None
    languageId: str | None = None
    isInvestmentStrategyEmpty: bool | None = None
    template: str | None = None
    domicileCountryId: str | None = None


class MarketCapitalization(ResponseBase):
    portfolioDate: date | None = None
    name: str | None = None
    avgMarketCap: float | None = None
    giant: float | None = None
    large: float | None = None
    medium: float | None = None
    small: float | None = None
    micro: float | None = None

class FundMarketCapitalizationResponse(ResponseBase):
    portfolioDate: date | None = None
    assetType: str | None = None
    currencyId: str | None = None
    fund: MarketCapitalization | None = None
    category: MarketCapitalization | None = None
    index: MarketCapitalization | None = None



class MaturitySchedule(ResponseBase):

    date: datetime | None = None
    name: str | None = None
    schedule: list[str] = Field(default_factory=list)


class FundMaturityResponse(ResponseBase):

    fund: MaturitySchedule | None = None
    benchMark: MaturitySchedule | None = None
    category: MaturitySchedule | None = None
    proxy: MaturitySchedule | None = None

    scheduleLabel: list[str] = Field(default_factory=list)



class DrawDownMeasure(ResponseBase):
    secId: str | None = None
    asOfDate: datetime | None = None

    upside: float | None = None
    downside: float | None = None
    maxDrawDown: float | None = None

    peakDate: datetime | None = None
    valleyDate: datetime | None = None
    duration: int | None = None

    isAddExtendedFlag: bool | None = None


class FundDrawDownResponse(ResponseBase):
    year: int | None = None

    maxDrawDownAsOfDate: datetime | None = None

    fundName: str | None = None
    indexName: str | None = None
    categoryName: str | None = None

    peakDate: datetime | None = None
    valleyDate: datetime | None = None
    duration: int | None = None

    inceptionDate: datetime | None = None

    calculationBenchmark: str | None = None
    cur: str | None = None

    measureMap: dict[str, DrawDownMeasure] = Field(
        default_factory=dict
    )




class CategoryMedalist(ResponseBase):
    secId: str | None = None
    endDate: datetime | None = None
    tradingSymbol: str | None = None
    legalName: str | None = None
    name: str | None = None

    medalistRating: str | None = None
    medalistRatingDate: str | None = None

    parentScoreType: str | None = None
    peopleScoreType: str | None = None
    processScoreType: str | None = None

    parentScore: str | None = None
    peopleScore: str | None = None
    processScore: str | None = None
    priceScore: str | None = None

    parentScoreLabel: str | None = None
    peopleScoreLabel: str | None = None
    processScoreLabel: str | None = None
    medalistRatingLabel: str | None = None

    analystDriven: str | None = None
    dataCoverage: str | None = None
    analystRating: str | None = None

    overallMorningstarRating: int | None = None
    overallMorningstarRatingAsOfDate: datetime | None = None
    ePUsedForOverallRating: bool | None = None

    trailingYearToDateReturn: float | None = None
    trailing1YearReturn: float | None = None
    trailing3YearReturn: float | None = None
    trailing5YearReturn: float | None = None

    ePUsedFor1YearReturn: bool | None = None
    ePUsedFor5YearReturn: bool | None = None
    ePUsedFor3YearReturn: bool | None = None

    expenseRatio: float | None = None
    managementExpenseRatio: float | None = None
    ongoingCharge: float | None = None

    baseCurrencyId: str | None = None
    tNAInShareClassCurrency: str | None = None
    flow1Yr: float | None = None

    fundShareClassTypeId: str | None = None
    fundShareClassTypeName: str | None = None
    lastShareClassNetAsset: float | None = None

    SecurityType: str | None = None

    morningstarRatingFor3Year: int | None = None
    morningstarRatingFor5Year: int | None = None
    morningstarRatingFor10Year: int | None = None

    process: str | None = None
    people: str | None = None
    parent: str | None = None

    sustainabilityFundQuintile: int | None = None

    isLowCarbon: str | None = None
    isDesignatedLowCarbon: str | None = None

    domicileCountryId: str | None = None
    disclosureCodes: str | None = None


class FundCategoryMedalistResponse(ResponseBase):
    userType: str | None = None
    categoryName: str | None = None
    secId: str | None = None
    name: str | None = None
    getCategoryId: str | None = None
    ticker: str | None = None

    categoryMedalist: list[CategoryMedalist] = []
    primaryMedalist: CategoryMedalist | None = None
    

class FundMetadataResponse(ResponseBase):
    secId: str | None = None
    fundId: str | None = None
    name: str | None = None
    tradingSymbol: str | None = None
    performanceId: str | None = None
    masterPortfolioId: str | None = None
    isin: str | None = None
    securityType: str | None = None
    shortCountryId: str | None = None
    categoryId: str | None = None
    domicileCountryId: str | None = None
    fundShareClassId: str | None = None

    assetType: str | None = None
    quoteTemplate: str | None = None
    quoteTemplateForEtf: str | None = None
    securityTemplate: str | None = None
    priceTemplate: str | None = None

    caFundCode: str | None = None
    alternativeFundCodes: str | None = None
    selectedFundCode: str | None = None

    baseCurrencyId: str | None = None
    performanceTemplate: str | None = None
    countryId: str | None = None
    broadCategoryGroupId: str | None = None
    template: str | None = None
    userType: str | None = None
    newAssetType: str | None = None

    countryOfSales18: int | None = None
    countryOfSales34: int | None = None
    newStatus: int | None = None

    legalStructure: str | None = None
    fundSubType: str | None = None
    taxClassDesignation: str | None = None

    is_ltaf: str | None = None
    is_eltif: str | None = None
    is_reit: str | None = None
    is_business_development_company: str | None = None

    morningstarIndex: str | None = None
    morningstarIndexId: str | None = None

    primaryProspectusBenchmarkIndex: str | None = None
    primaryProspectusBenchmarkIndexId: str | None = None

    morningstarCategoryIndex: str | None = None
    morningstarCategoryIndexId: str | None = None

    hasParent: bool | None = None


class FundMorningStarAnalystRatingResponse(ResponseBase):
    morningstarRatingFor3Year: int | None = None
    morningstarRatingFor5Year: int | None = None
    morningstarRatingFor10Year: int | None = None
    overallMorningstarRating: int | None = None

    categoryMedalist: list[CategoryMedalist] = Field(default_factory=list)
    primaryMedalist: CategoryMedalist | None = None

    analystRating: str | None = None
    analystRatingDate: datetime | None = None
    morningstarRatingDate: datetime | None = None

    history: list[dict[str, Any]] = Field(default_factory=list)

    userType: str | None = None
    categoryName: str | None = None

    flagshipShareClassID: str | None = None
    flagshipName: str | None = None
    isAusFlagship: bool | None = None

    quantHistory: list[dict[str, Any]] = Field(default_factory=list)
    quantRating: str | None = None
    quantRatingDate: datetime | None = None

class FundAnalysisSection(ResponseBase):
    authorId: int | None = None
    title: str | None = None
    publishDate: datetime | None = None
    scorePublishDate: datetime | None = None
    ratingScale: str | None = None
    rating: str | None = None
    ratingType: str | None = None
    authorName: str | None = None
    content: str | None = None
    authorTitle: str | None = None


class FundAnalysisECL(ResponseBase):
    sustainabilityDistribution: dict | None = None
    assetManager: dict | None = None


class FundMorningStarOpinionResponse(ResponseBase):
    morningstarMedalistRatingMethodologyVersion: str | None = None
    priceScore: float | None = None

    analysis: FundAnalysisSection | None = None
    process: FundAnalysisSection | None = None
    parent: FundAnalysisSection | None = None
    people: FundAnalysisSection | None = None
    price: FundAnalysisSection | None = None
    performance: FundAnalysisSection | None = None

    reasonMissing: str | None = None
    notes: str | None = None
    recentNotes: str | None = None

    processText: list[str] = Field(default_factory=list)
    portfolioText: list[str] | None = None

    ecl: FundAnalysisECL | None = None

    userType: str | None = None
    id: int | None = None
    rpsCovered: bool | None = None
    isLocalized: bool | None = None
    shareClassId: str | None = None
    isRatingV2: bool | None = None

    suitability: str | None = None
    fundamental: str | None = None
    fees: str | None = None
    portfolioConstruction: str | None = None
    alternatives: str | None = None

    analystDrivenPortion: str | None = None
    dataCoverage: str | None = None

    translationautomated: bool | None = None
    disclosureCodes: str | None = None
    disclosureDescriptions: str | None = None


class FixedIncomePrimaryData(ResponseBase):
    Negative: float | None = None
    zeroToOne: float | None = Field(default=None, alias="0 to 1%")
    oneToThree: float | None = Field(default=None, alias="1 to 3%")
    threeToFive: float | None = Field(default=None, alias="3 to 5%")
    fiveToSeven: float | None = Field(default=None, alias="5 to 7%")
    sevenToTen: float | None = Field(default=None, alias="7 to 10%")
    tenToTwenty: float | None = Field(default=None, alias="10 to 20%")
    greaterThanTwenty: float | None = Field(
        default=None,
        alias="Greater than 20%"
    )
    Unknown: float | None = None
    NotApplicable: float | None = Field(
        default=None,
        alias="Not Applicable"
    )
    weight: float | None = None


class FixedIncomeSecondaryData(ResponseBase):
    secondaryAttributeName: str | None = None
    weight: float | None = None
    primaryData: FixedIncomePrimaryData | None = None


class FundMultiLevelFixedIncomeResponse(ResponseBase):
    fundName: str | None = None
    assetType: str | None = None
    asOfDate: datetime | None = None
    primary: str | None = None
    secondary: str | None = None

    data: list[FixedIncomeSecondaryData] = Field(default_factory=list)


class FundOtherFeeResponse(ResponseBase):

    domicileCountryId: str | None = None
    priceTemplate: str | None = None
    entryFee: float | None = None
    exitFee: float | None = None
    maxEntryCost: float | None = None
    maxExitCost: float | None = None
    minInitialInvestment: float | None = None
    minInvestmentCurrency: str | None = None

class Ownership(ResponseBase):

    portfolioDate: datetime | None = None
    scaledSizeScore: float | None = None
    scaledStyleScore: float | None = None
    sizeVariance: float | None = None
    styleVariance: float | None = None
    rho: float | None = None
    secId: str | None = None
    name: str | None = None
    objectZone75Percentile: float | None = None


class FundOwnershipResponse(ResponseBase):

    portfolioDate: datetime | None = None
    fund: Ownership | None = None
    benchmark: Ownership | None = None
    category: Ownership | None = None


class ParentMedal(ResponseBase):
    rating: str | None = None
    medalistRating: str | None = None
    medalistRatingLabel: str | None = None
    disclosureCodes: list[str] = Field(default_factory=list)
    calendarYearFlow: float | None = None
    netAsset: float | None = None
    epUsedFor3YearReturn: str | None = None
    trailing3YearReturn: float | None = None
    trailing3YearReturnRank: int | None = None
    fundShareClassId: str | None = None
    name: str | None = None
    returnEndDate: datetime | None = None
    fundId: str | None = None
    secId: str | None = None
    securityType: str | None = None

class FundParentMedalResponse(ResponseBase):

    userType: str | None = None
    analystRatingFundList: list[ParentMedal] = Field(default_factory=list)
    footerFundFlowDate: datetime | None = None
    footerReturnDate: datetime | None = None
    currency: str | None = None
    noPremiumChinaFund: bool | None = None

class ParentMedal(ResponseBase):

    rating: str | None = None
    medalistRating: str | None = None
    medalistRatingLabel: str | None = None
    disclosureCodes: list[str] = Field(default_factory=list)
    calendarYearFlow: float | None = None
    netAsset: float | None = None
    epUsedFor3YearReturn: str | None = None
    trailing3YearReturn: float | None = None
    trailing3YearReturnRank: int | None = None
    fundShareClassId: str | None = None
    name: str | None = None
    returnEndDate: datetime | None = None
    fundId: str | None = None
    secId: str | None = None
    securityType: str | None = None

class FundParentMedalResponse(ResponseBase):
    
    userType: str | None = None
    analystRatingFundList: list[ParentMedal] = Field(default_factory=list)
    footerFundFlowDate: datetime | None = None
    footerReturnDate: datetime | None = None
    currency: str | None = None
    noPremiumChinaFund: bool | None = None


class FundParentMstarRating(ResponseBase):

    rating: str | None = None
    medalistRating: str | None = None
    medalistRatingLabel: str | None = None
    shareClassCount: int | None = None
    percent: float | None = None
    noPremiumChinaFund: bool | None = None

class FundParentMstarRatingResponse(ResponseBase):

    ratings: list[FundParentMstarRating] = Field(default_factory=list)



class FundRatingChange(ResponseBase):

    fundName: str | None = None

    mstarCurrRating: str | None = None
    mstarPrevRating: str | None = None
    mstarCurrRatingValue: float | None = None
    mstarPrevRatingValue: float | None = None

    medalistCurrRating: str | None = None
    medalistPrevRating: str | None = None

    currRatingDisclosureCodes: list[str] = Field(
        default_factory=list
    )

    medalistCurrRatingLabel: str | None = None
    medalistPrevRatingLabel: str | None = None

    currRatingDate: datetime | None = None
    prevRatingDate: datetime | None = None

    medalistCurrRatingDate: datetime | None = None
    medalistPrevRatingDate: datetime | None = None

    netAsset: float | None = None
    fundId: str | None = None
    securityType: str | None = None
    secId: str | None = None


class FundParentRatingRecentChangeResponse(ResponseBase):

    topAnalystRatingUpDownList: list[FundRatingChange] = Field(
        default_factory=list
    )

    userType: str | None = None
    currency: str | None = None
    securityType: str | None = None
    name: str | None = None
    secId: str | None = None
    noPremiumChinaFund: bool | None = None

class FundParentSummaryResponse(ResponseBase):
    secId: str | None = None
    fundId: str | None = None
    companyId: str | None = None
    marketName: str | None = None
    firmName: str | None = None
    currency: str | None = None
    netAsset: float | None = None
    netFlowTTM: float | None = None
    netAssetTTM: float | None = None
    assetGrowthRate: float | None = None
    numFund: int | None = None
    managerRetention5Year: float | None = None
    template: str | None = None
    domicileCountryId: str | None = None



class FundAdvisor(ResponseBase):


    advisorId: str | None = None
    advisorDisplayName: str | None = None
    regionId: str | None = None
    languageId: str | None = None
    subAdvisorId: str | None = None
    subAdvisorName: str | None = None


class FundManager(ResponseBase):

    personId: str | None = None
    familyName: str | None = None
    middleName: str | None = None
    givenName: str | None = None
    startDate: datetime | None = None
    ownershipLevelId: str | None = None
    endDate: datetime | None = None
    gender: str | None = None
    genderSourceType: str | None = None


class FundPeopleResponse(ResponseBase):

    inceptionDate: datetime | None = None
    averageManagerTenure: float | None = None
    longestManagerTenure: float | None = None
    advisorType: str | None = None
    subadvised: str | None = None
    managerCount: int | None = None
    womenOnTeams: float | None = None

    advisorList: list[FundAdvisor] = Field(default_factory=list)
    subAdvisorList: list[FundAdvisor] = Field(default_factory=list)
    currentManagerList: list[FundManager] = Field(default_factory=list)
    pastManagerList: list[FundManager] = Field(default_factory=list)

    lastTurnoverRatio: float | None = None
    longestTenureStartDate: date | None = None


class FundPerformanceTableData(ResponseBase):
    label: str | None = None
    endDate: datetime | None = None
    datum: list[str | None] = Field(default_factory=list)
    epFlag: list[bool] = Field(default_factory=list)


class FundPerformanceTable(ResponseBase):
    columnDefs: list[str] = Field(default_factory=list)
    growth10KReturnData: list[FundPerformanceTableData] = Field(default_factory=list)


class FundPerformanceCurrentValue(ResponseBase):
    type: str | None = None
    name: str | None = None
    baseCurrency: str | None = None
    currentValue: str | None = None
    currentSymbol: str | None = None


class FundPerformanceTableResponse(ResponseBase):
    userType: str | None = None
    baseCurrency: str | None = None
    domicileCountryId: str | None = None
    asOfDate: datetime | None = None
    startDate: datetime | None = None
    categoryName: str | None = None
    indexName: str | None = None

    table: FundPerformanceTable | None = None
    currentValues: list[FundPerformanceCurrentValue] = Field(default_factory=list)

    restructureDate: datetime | None = None

class FundHoldingSummary(ResponseBase):
    portfolioDate: datetime | None = None
    topHoldingWeighting: float | None = None
    equityNumberOfHolding: int | None = None
    fixedIncomeNumberOfHolding: int | None = None
    numberOfHolding: int | None = None
    numberOfOtherHolding: int | None = None
    lastTurnover: float | None = None
    LastTurnoverDate: datetime | None = None
    secId: str | None = None
    averageTurnoverRatio: float | None = None
    womenDirectors: float | None = None
    womenExecutives: float | None = None


class FundHoldingActiveShare(ResponseBase):
    activeShareValue: float | None = None
    activeShareDate: datetime | None = None
    etfBenchmarkProxyName: str | None = None
    primaryProspectusBenchmark: str | None = None


class FundHolding(ResponseBase):
    securityName: str | None = None
    secId: str | None = None
    performanceId: str | None = None
    holdingTypeId: str | None = None
    weighting: float | None = None
    numberOfShare: float | None = None
    marketValue: float | None = None
    shareChange: float | None = None
    country: str | None = None
    ticker: str | None = None
    totalReturn1Year: float | None = None
    forwardPERatio: float | None = None
    stockRating: str | None = None
    assessment: str | None = None
    economicMoat: str | None = None
    sector: str | None = None
    sectorCode: str | None = None
    holdingTrend: str | dict | None = None
    holdingType: str | None = None
    isin: str | None = None
    cusip: str | None = None
    secondarySectorId: str | None = None
    superSectorName: str | None = None
    primarySectorName: str | None = None
    secondarySectorName: str | None = None
    firstBoughtDate: datetime | None = None
    maturityDate: datetime | None = None
    coupon: float | None = None
    currency: str | None = None
    localCurrencyCode: str | None = None
    prospectusNetExpenseRatio: float | None = None
    oneYearReturn: float | None = None
    morningstarRating: str |float | None  = None
    ePUsedForOverallRating: int | None = None
    analystRating: str | None = None
    medalistRating: str | None = None
    medalistRatingLabel: str | None = None
    disclosureCodes: list[str] | None = None
    overallRatingPublishDateUtc: datetime | None = None
    totalAssets: float | None = None
    ttmYield: float | None = None
    epUsedFor1YearReturn: int | None = None
    morningstarCategory: str | None = None
    totalAssetsMagnitude: str | None = None
    lastTurnoverRatio: float | None = None
    susEsgRiskScore: float | None = None
    susEsgRiskGlobes: float | None = None
    esgAsOfDate: datetime | None = None
    susEsgRiskCategory: str | None = None
    managementExpenseRatio: float | None = None
    qualRating: str | None = None
    quantRating: str | None = None
    bestRatingType: str | None = None
    securityType: str | None = None
    domicileCountryId: str | None = None
    currencyName: str | None = None
    originalMarketValue: float | None = None
    isMomentumFilterFlag: bool | None = None


class FundHoldingPage(ResponseBase):
    pageSize: int | None = None
    pageNumber: int | None = None
    totalPage: int | None = None
    numberOfCurPageHolding: int | None = None
    numberOfAllHolding: int | None = None
    holdingList: list[FundHolding] = Field(default_factory=list)
    previousPeriodsDate: datetime | None = None


class FundPositionResponse(ResponseBase):
    masterPortfolioId: str | None = None
    secId: str | None = None
    baseCurrencyId: str | None = None
    domicileCountryId: str | None = None

    numberOfHolding: int | None = None
    numberOfEquityHolding: int | None = None
    numberOfBondHolding: int | None = None
    numberOfOtherHolding: int | None = None

    numberOfHoldingShort: int | None = None
    numberOfEquityHoldingShort: int | None = None
    numberOfBondHoldingShort: int | None = None
    numberOfOtherHoldingShort: int | None = None

    topNCount: int | None = None
    portfolioSuppression: str | None = None
    assetType: str | None = None

    holdingSummary: FundHoldingSummary | None = None
    holdingActiveShare: FundHoldingActiveShare | None = None

    equityHoldingPage: FundHoldingPage | None = None
    boldHoldingPage: FundHoldingPage | None = None
    otherHoldingPage: FundHoldingPage | None = None

    userType: str | None = None
    portfolioLastestDateFooter: datetime | None = None
    noPremiumChinaFund: bool | None = None

    numberOfEquityHoldingPer: float | None = None
    numberOfBondHoldingPer: float | None = None
    numberOfOtherHoldingPer: float | None = None

class FundProductInvolvementItem(ResponseBase):
    label: str | None = None
    fundPercent: str | None = None
    categoryPercent: str | None = None
    employsExclusions: str | None = None


class FundProductInvolvmentResponse(ResponseBase):
    fundEffectiveDate: datetime | None = None
    categoryEffectiveDate: datetime | None = None
    excludesEffectiveDate: datetime | None = None
    portfolioDate: datetime | None = None
    categoryName: str | None = None
    categoryAsOfDate: datetime | None = None

    businessPractices: list[FundProductInvolvementItem] = Field(default_factory=list)
    defenceAndMilitary: list[FundProductInvolvementItem] = Field(default_factory=list)
    energy: list[FundProductInvolvementItem] = Field(default_factory=list)
    environment: list[FundProductInvolvementItem] = Field(default_factory=list)
    healthAndLife: list[FundProductInvolvementItem] = Field(default_factory=list)
    valueBased: list[FundProductInvolvementItem] = Field(default_factory=list)

class FundProxyVotingResolution(ResponseBase):
    voteCount: str | None = None
    supportPer: str | None = None
    againstPer: str | None = None
    abstainedPer: str | None = None


class FundProxyVotingManagement(ResponseBase):
    proxyYear: str | None = None
    fundId: str | None = None
    oneYrAdvisoryVoteFreq: str | None = None
    twoYrAdvisoryVoteFreq: str | None = None
    threeYrAdvisoryVoteFreq: str | None = None
    voteCountAdvisoryVoteFreq: str | None = None

    allManagementResolution: FundProxyVotingResolution | None = None
    advisoryVoteOnExecutiveComp: FundProxyVotingResolution | None = None
    auditorRactification: FundProxyVotingResolution | None = None
    directElection: FundProxyVotingResolution | None = None
    compensation: FundProxyVotingResolution | None = None


class FundProxyVotingManagementResponse(ResponseBase):
    template: str | None = None
    managementList: list[FundProxyVotingManagement] = Field(default_factory=list)

class FundProxyVotingShareholder(ResponseBase):
    year: str | None = None

    boardGovernance: FundProxyVotingResolution | None = None
    climateChange: FundProxyVotingResolution | None = None
    directorElections: FundProxyVotingResolution | None = None
    environment: FundProxyVotingResolution | None = None
    esgGovernanceArrangements: FundProxyVotingResolution | None = None
    executiveCompensation: FundProxyVotingResolution | None = None
    humanAndWorkersRights: FundProxyVotingResolution | None = None
    humaneTreatmentOfAnimals: FundProxyVotingResolution | None = None
    militarismAndAggression: FundProxyVotingResolution | None = None
    otherCorporateGovernance: FundProxyVotingResolution | None = None
    otherEnvironmentalAndSocial: FundProxyVotingResolution | None = None
    politicalInfluence: FundProxyVotingResolution | None = None
    publicHealthOrProductSafety: FundProxyVotingResolution | None = None
    shareholderMeetingsAndProxyProcess: FundProxyVotingResolution | None = None
    shareholderRights: FundProxyVotingResolution | None = None
    strategyOrBusiness: FundProxyVotingResolution | None = None


class FundProxyVotingShareHolderResponse(ResponseBase):
    template: str | None = None
    shareholderList: list[FundProxyVotingShareholder] = Field(default_factory=list)

class FundTopProductInvolvementCategories(ResponseBase):
    Animal_Testing: float | None = None
    Catholic_Values: float | None = None
    Military_Contracting: float | None = None
    Nuclear: float | None = None
    Controversial_Weapons: float | None = None
    Thermal_Coal: float | None = None


class FundQuoteResponse(ResponseBase):
    taxClassDesignation: str | None = None
    nCENAverageNetAssets: float | None = None
    totalLeverage: float | None = None
    totalLeverageRatio: float | None = None
    prospectusBenchmarkName: str | None = None
    primaryIndexNameNew: str | None = None
    index: str | None = None
    tNAInShareClassCurrency: float | None = None
    sECYield: float | None = None
    trailing1DayReturn: float | None = None
    trailing1DayReturnAsOfDate: datetime | None = None
    yield12Month: float | None = None
    trailing7DayYield: float | None = None
    expenseRatio: float | None = None
    morningstarFeeLevel: str | None = None
    morningstarFeeLevelBroad: str | None = None
    inceptionDate: datetime | None = None
    minimumInitialInvestment: float | None = None
    lastTurnoverRatio: float | None = None
    equityStyleBox: int | None = None
    expense: float | None = None
    load: float | None = None
    iFICRiskClassification: str | None = None
    managementExpenseRatio: float | None = None
    fundShareClassTypeName: str | None = None
    fundShareClassTypeId: str | None = None
    fixedIncomeStyleBox: int | None = None
    reportDate: datetime | None = None
    semiManagementExpenseRatio: float | None = None
    semiAnnualReportDate: datetime | None = None
    isMonthlyRatio: bool | None = None
    expenseRatioDate: datetime | None = None
    annualReportNetExpenseRatioDate: datetime | None = None
    monthlyNetExpenseRatioDate: datetime | None = None
    annualReportNetExpenseRatio: float | None = None
    monthlyNetExpenseRatio: float | None = None
    repurchase_offer_frequency: str | None = None
    repurchase_offer_intended_frequency: str | None = None
    countryAvailableForSale: str | None = None
    prospectusAdjustedExpenseRatio: float | None = None
    capitalCommitment: float | None = None
    end_date: datetime | None = None
    total_cost_estimate: float | None = None
    adjusted_cost_estimate: float | None = None
    totalAsset: float | None = None
    secId: str | None = None
    ticker: str | None = None
    fundSubType: str | None = None
    userType: str | None = None
    investmentName: str | None = None
    isin: str | None = None
    morningstarRating: str | None = None
    morningstarRatingAsOfDate: datetime | None = None
    analystRating: str | None = None
    hasExtendedPerformance: bool | None = None
    domicileCountryId: str | None = None
    baseCurrencyId: str | None = None
    caFundCode: str | None = None
    dayEndReturnDate: datetime | None = None
    returnEndDate: datetime | None = None
    template: str | None = None
    templateWithAssetType: str | None = None
    categoryName: str | None = None
    nav: float | None = None
    status: str | None = None
    APIRCode: str | None = None
    securityType: str | None = None
    alternativeFundCodes: list[str] | None = None
    selectedFundCode: str | None = None
    hasAnalystRating: bool | None = None
    hasQuantRating: bool | None = None
    analystRatingDate: datetime | None = None
    surveyedFundSize: float | None = None
    altStyle: str | None = None
    adjustedExpenseRatio: float | None = None
    productInvolvementEffectiveDate: datetime | None = None

    topProductInvolvementCategories: FundTopProductInvolvementCategories | None = None

    sustainabilityFundQuintile: int | None = None
    sustainabilityAsOfDate: datetime | None = None
    isLowCarbon: bool | None = None
    isDesignatedLowCarbon: str | None = None
    medalistRatingLabel: str | None = None
    medalistRating: str | None = None
    medalistRatingDate: str | None = None
    medalistRatingScale: str | None = None
    hasMedalistRating: bool | None = None
    analystScale: str | None = None
    parentScale: str | None = None
    peopleScale: str | None = None
    processScale: str | None = None
    analystDrivenProportion: str | None = None
    dataCoverage: str | None = None
    parentScore: str | None = None
    peopleScore: str | None = None
    priceScore: str | None = None
    processScore: str | None = None
    parentScoreLabel: str | None = None
    peopleScoreLabel: str | None = None
    processScoreLabel: str | None = None
    parentScoreType: str | None = None
    peopleScoreType: str | None = None
    processScoreType: str | None = None
    assetType: str | None = None
    disclosureCodes: list[str] = Field(default_factory=list)
    disclosureDescriptions: list[str] | None = None
    fundExpensesRatio: float | None = None
    symbol: str | None = None

class FundRegionalSectorPortfolio(ResponseBase):
    portfolioDate: datetime | None = None
    masterPortfolioId: str | None = None
    northAmerica: float | None = None
    unitedKingdom: float | None = None
    europeDeveloped: float | None = None
    europeEmerging: float | None = None
    africaMiddleEast: float | None = None
    japan: float | None = None
    australasia: float | None = None
    asiaDeveloped: float | None = None
    asiaEmerging: float | None = None
    latinAmerica: float | None = None


class FundRegionalSectorResponse(ResponseBase):
    fundPortfolio: FundRegionalSectorPortfolio | None = None
    categoryPortfolio: FundRegionalSectorPortfolio | None = None
    indexPortfolio: FundRegionalSectorPortfolio | None = None

    categoryName: str | None = None
    indexName: str | None = None
    fundName: str | None = None
    assetType: str | None = None

class FundRegionalSectorCountryRegion(ResponseBase):
    name: str | None = None
    percent: float | None = None


class FundRegionalSectorIncludeCountryPortfolio(ResponseBase):
    countries: list[FundRegionalSectorCountryRegion] = Field(default_factory=list)
    regions: list[FundRegionalSectorCountryRegion] = Field(default_factory=list)
    portfolioDate: datetime | None = None


class FundRegionalSectorIncludeCountryResponse(ResponseBase):
    fundPortfolio: FundRegionalSectorIncludeCountryPortfolio | None = None
    categoryPortfolio: FundRegionalSectorIncludeCountryPortfolio | None = None
    indexPortfolio: FundRegionalSectorIncludeCountryPortfolio | None = None

    categoryName: str | None = None
    indexName: str | None = None
    fundName: str | None = None
    assetType: str | None = None

class FundRiskReturnExtendedPerformanceData(ResponseBase):
    ePUsedFor1YearFlag: bool | None = None
    ePUsedFor3YearFlag: bool | None = None
    ePUsedFor5YearFlag: bool | None = None
    ePUsedFor10YearFlag: bool | None = None
    ePUsedFor15YearFlag: bool | None = None


class FundRiskReturnPeriod(ResponseBase):
    trailingReturn: float | None = None
    trailingReturnPrice: float | None = None
    standardDeviation: float | None = None


class FundRiskReturnScatterplot(ResponseBase):
    standardDeviationEndDate: datetime | None = None
    trailingReturnEndDate: datetime | None = None
    trailingReturnPriceEndDate: datetime | None = None

    for1Year: FundRiskReturnPeriod | None = None
    for3Year: FundRiskReturnPeriod | None = None
    for5Year: FundRiskReturnPeriod | None = None
    for10Year: FundRiskReturnPeriod | None = None
    for15Year: FundRiskReturnPeriod | None = None
    forLongestTenure: FundRiskReturnPeriod | None = None


class FundRiskReturnScatterPlotResponse(ResponseBase):
    fundName: str | None = None
    categoryName: str | None = None
    indexName: str | None = None
    cur: str | None = None
    isUKCefTemplateAvailable: bool | None = None

    extendedPerformanceData: FundRiskReturnExtendedPerformanceData | None = None

    fundScatterplot: FundRiskReturnScatterplot | None = None
    categoryScatterplot: FundRiskReturnScatterplot | None = None
    indexScatterplot: FundRiskReturnScatterplot | None = None

class FundRiskReturnSummaryPeriod(ResponseBase):
    epUsedFlag: bool | None = None
    riskVsCategory: int | None = None
    returnVsCategory: int | None = None
    numberOfFunds: int | None = None


class FundRiskReturnSummaryResponse(ResponseBase):
    endDate: datetime | None = None
    categoryName: str | None = None

    for3Year: FundRiskReturnSummaryPeriod | None = None
    for5Year: FundRiskReturnSummaryPeriod | None = None
    for10Year: FundRiskReturnSummaryPeriod | None = None

class FundRiskScoreRange(ResponseBase):
    riskScoreRegion: str | None = None
    rangeName: str | None = None
    effectiveDate: date | None = None
    riskLevel: str | None = None
    maximumScore: int | None = None
    minimumScore: int | None = None
    rangeDisplay: str | None = None


class FundRiskScoreResponse(ResponseBase):
    riskScore: str | None = None
    riskLevel: str | None = None
    asOfDate: datetime | None = None
    portfolioDate: datetime | None = None
    privateAllocationPercent: float | None = None
    pricingFrequencyName: str | None = None

    riskScoreRangeList: list[FundRiskScoreRange] = Field(default_factory=list)

class FundRiskVolatilityExtendedPerformanceData(ResponseBase):
    ePUsedFor1YearFlag: bool | None = None
    ePUsedFor3YearFlag: bool | None = None
    ePUsedFor5YearFlag: bool | None = None
    ePUsedFor10YearFlag: bool | None = None
    ePUsedFor15YearFlag: bool | None = None


class FundRiskVolatilityPeriod(ResponseBase):
    alpha: float | None = None
    beta: float | None = None
    rSquared: float | None = None
    standardDeviation: float | None = None
    sharpeRatio: float | None = None


class FundRiskVolatilityData(ResponseBase):
    primaryIndexNameNew: str | None = None
    bestFitIndexName: str | None = None
    bestFitAlphaFor3Year: float | None = None
    bestFitBetaFor3Year: float | None = None
    bestFitRSquaredFor3Year: float | None = None
    endDate: datetime | None = None

    for1Year: FundRiskVolatilityPeriod | None = None
    for3Year: FundRiskVolatilityPeriod | None = None
    for5Year: FundRiskVolatilityPeriod | None = None
    for10Year: FundRiskVolatilityPeriod | None = None
    for15Year: FundRiskVolatilityPeriod | None = None
    forLongestTenure: FundRiskVolatilityPeriod | None = None


class FundRiskVolatilityResponse(ResponseBase):
    fundName: str | None = None
    categoryName: str | None = None
    indexName: str | None = None
    calculationBenchmark: str | None = None

    extendedPerformanceData: FundRiskVolatilityExtendedPerformanceData | None = None

    fundRiskVolatility: FundRiskVolatilityData | None = None
    categoryRiskVolatility: FundRiskVolatilityData | None = None
    indexRiskVolatility: FundRiskVolatilityData | None = None

    cur: str | None = None

class FundSalesFees(ResponseBase):
    frontloadFee: list[float | None] = Field(default_factory=list)
    frontloadFeeLowBreakpoint: list[float | None] = Field(default_factory=list)
    deferredloadFee: list[float | None] = Field(default_factory=list)
    redemptionFeeLowBreakpoint: list[float | None] = Field(default_factory=list)
    redemptionFee: list[float | None] = Field(default_factory=list)
    deferredloadFeeLowBreakpoint: list[float | None] = Field(default_factory=list)


class FundSalesFeesResponse(ResponseBase):
    salesFees: FundSalesFees | None = None
    minInitialInvestment: float | None = None
    currencyId: str | None = None
    minInvestmentCurrency: str | None = None
    frontloadFeeBreakpointUnit: str | None = None
    frontloadFeeUnit: str | None = None
    redemptionFeeBreakpointUnit: str | None = None
    redemptionFeeUnit: str | None = None
    deferredloadFeeBreakpointUnit: str | None = None
    deferredloadFeeUnit: str | None = None
    minimumInitialInvestmentUnit: str | None = None

class FundSectorFixedIncomePortfolio(ResponseBase):
    portfolioDate: datetime | None = None
    government: float | None = None
    municipal: float | None = None
    corporate: float | None = None
    securitized: float | None = None
    cashAndEquivalents: float | None = None
    derivative: float | None = None


class FundSectorEquityPortfolio(ResponseBase):
    portfolioDate: datetime | None = None
    basicMaterials: float | None = None
    consumerCyclical: float | None = None
    financialServices: float | None = None
    realEstate: float | None = None
    communicationServices: float | None = None
    energy: float | None = None
    industrials: float | None = None
    technology: float | None = None
    consumerDefensive: float | None = None
    healthcare: float | None = None
    utilities: float | None = None


class FundSectorFixedIncome(ResponseBase):
    fundPortfolio: FundSectorFixedIncomePortfolio | None = None
    categoryPortfolio: FundSectorFixedIncomePortfolio | None = None
    indexPortfolio: FundSectorFixedIncomePortfolio | None = None

    categoryName: str | None = None
    indexName: str | None = None
    fundName: str | None = None
    assetType: str | None = None


class FundSectorEquity(ResponseBase):
    fundPortfolio: FundSectorEquityPortfolio | None = None
    categoryPortfolio: FundSectorEquityPortfolio | None = None
    indexPortfolio: FundSectorEquityPortfolio | None = None

    categoryName: str | None = None
    indexName: str | None = None
    fundName: str | None = None
    assetType: str | None = None


class FundSectorResponse(ResponseBase):
    FIXEDINCOME: FundSectorFixedIncome | None = None
    EQUITY: FundSectorEquity | None = None
    assetType: str | None = None

class FundSnapshotCurrency(ResponseBase):
    Id: str | None = None


class FundSnapshotValue(ResponseBase):
    Unit: int | None = None
    Value: float | None = None


class FundSnapshotDateValue(ResponseBase):
    Date: datetime | None = None
    Value: float | None = None


class FundSnapshotNetAssetValue(ResponseBase):
    CurrencyId: str | None = None
    DayEndDate: datetime | None = None
    DayEndValue: float | None = None
    MonthEndDate: datetime | None = None
    MonthEndValue: float | None = None


class FundSnapshotSRRI(ResponseBase):
    Date: datetime | None = None
    Rank: int | None = None


class FundSnapshotYieldHistory(ResponseBase):
    Type: str | None = None
    Value: float | None = None
    EndDate: datetime | None = None


class FundSnapshotRiskRating(ResponseBase):
    Date: datetime | None = None
    TimePeriod: str | None = None
    RatingValue: int | None = None
    RiskAdjustedReturn: float | None = None
    RiskRatingValue: int | None = None
    RiskScore: float | None = None
    CategoryRank: float | None = None
    PerformanceRatingValue: int | None = None


class FundSnapshotPurchaseDetails(ResponseBase):
    Currency: FundSnapshotCurrency | None = None
    InitialInvestment: FundSnapshotValue | None = None
    SubsequentInvestment: FundSnapshotValue | None = None
    FrontLoad: FundSnapshotValue | None = None
    RedemptionFee: FundSnapshotValue | None = None
    DeferLoad: FundSnapshotValue | None = None


class FundSnapshotLastPrice(ResponseBase):
    Date: datetime | None = None
    MarketDate: date | None = None
    MarketTime: str | None = None
    MarketTimeZone: str | None = None
    Value: float | None = None
    Currency: FundSnapshotCurrency | None = None


class FundSnapshotCompany(ResponseBase):
    Name: str | None = None
    AddressLine1: str | None = None
    Phone: str | None = None
    City: str | None = None
    Country: str | None = None
    PostalCode: str | None = None
    Homepage: str | None = None


class FundSnapshotManager(ResponseBase):
    ManagerId: int | None = None
    DisplayPreference: int | None = None
    GivenName: str | None = None
    FamilyName: str | None = None
    StartDate: datetime | None = None
    ManagerProvidedBiography: str | None = None


class FundSnapshotReturn(ResponseBase):
    Value: float | None = None
    Annualized: bool | None = None
    Date: datetime | None = None
    TimePeriod: str | None = None


class FundSnapshotPerformance(ResponseBase):
    CurrencyId: str | None = None
    Date: datetime | None = None
    StartDate: datetime | None = None
    Type: str | None = None
    Frequency: str | None = None
    TimePeriod: str | None = None
    ReturnType: str | None = None
    Return: list[FundSnapshotReturn] = Field(default_factory=list)


class FundSnapshotRiskStatisticValue(ResponseBase):
    Value: float | None = None
    Count: int | None = None
    Frequency: str | None = None
    TimePeriod: str | None = None
    Date: datetime | None = None


class FundSnapshotRiskStatistics(ResponseBase):
    CurrencyId: str | None = None
    CurrencyOption: str | None = None
    Date: datetime | None = None
    Type: str | None = None
    ReturnType: str | None = None
    benchmarkType: str | None = None

    Alphas: list[FundSnapshotRiskStatisticValue] = Field(default_factory=list)
    Betas: list[FundSnapshotRiskStatisticValue] = Field(default_factory=list)
    RSquareds: list[FundSnapshotRiskStatisticValue] = Field(default_factory=list)
    InformationRatios: list[FundSnapshotRiskStatisticValue] = Field(default_factory=list)
    TrackingErrors: list[FundSnapshotRiskStatisticValue] = Field(default_factory=list)
    ArithmeticMeans: list[FundSnapshotRiskStatisticValue] = Field(default_factory=list)
    StandardDeviations: list[FundSnapshotRiskStatisticValue] = Field(default_factory=list)
    SharpeRatios: list[FundSnapshotRiskStatisticValue] = Field(default_factory=list)
    MaximumReturns: list[FundSnapshotRiskStatisticValue] = Field(default_factory=list)
    MinimumReturns: list[FundSnapshotRiskStatisticValue] = Field(default_factory=list)
    NumberOfPositives: list[FundSnapshotRiskStatisticValue] = Field(default_factory=list)
    NumberOfNegatives: list[FundSnapshotRiskStatisticValue] = Field(default_factory=list)


class FundSnapshotGrowthHistory(ResponseBase):
    EndDate: datetime | None = None
    Value: float | None = None


class FundSnapshotGrowthOf10K(ResponseBase):
    CurrencyId: str | None = None
    NumberOfYears: int | None = None
    StartValue: float | None = None
    HistoryDetails: list[FundSnapshotGrowthHistory] = Field(default_factory=list)
    PeriodCalculation: str | None = None


class FundSnapshotBreakdownValue(ResponseBase):
    Value: float | None = None
    Type: str | None = None


class FundSnapshotBreakdown(ResponseBase):
    Type: str | None = None
    SalePosition: str | None = None
    NotClassified: float | None = None
    BreakdownValues: list[FundSnapshotBreakdownValue] = Field(default_factory=list)


class FundSnapshotMarketValue(ResponseBase):
    Value: float | None = None
    CurrencyId: str | None = None
    SalePosition: str | None = None


class FundSnapshotEquityStatistics(ResponseBase):
    StyleBox: int | None = None
    StyleScore: float | None = None
    SizeScore: float | None = None
    ProspectiveEarningsYield: float | None = None
    ProspectiveBookValueYield: float | None = None
    ProspectiveRevenueYield: float | None = None
    ProspectiveCashFlowYield: float | None = None
    ProspectiveDividendYield: float | None = None
    Forecasted5YearEarningsGrowth: float | None = None
    ForecastedEarningsGrowth: float | None = None
    ForecastedBookValueGrowth: float | None = None
    ForecastedRevenueGrowth: float | None = None
    ForecastedCashFlowGrowth: float | None = None
    MarketCapital: float | None = None
    DTC: float | None = None
    ROA: float | None = None
    ROE: float | None = None
    NetMargin: float | None = None
    EarningsYield: float | None = None
    BookValueYield: float | None = None
    RevenueYield: float | None = None
    CashFlowYield: float | None = None
    Past3YearEarningsGrowth: float | None = None
    EconomicMoatScore: float | None = None
    FreeCashFlowYield: float | None = None
    ROIC: float | None = None
    FinancialHealthGrade: float | None = None
    ProfitabilityGrade: float | None = None
    GrowthGrade: float | None = None
    CashReturn: float | None = None


class FundSnapshotBondStatistics(ResponseBase):
    AverageCoupon: float | None = None
    AveragePrice: float | None = None
    CurrentYield: float | None = None


class FundSnapshotPortfolioHolding(ResponseBase):
    Id: str | None = None
    ExternalId: str | None = None
    DetailHoldingTypeId: str | None = None
    ExternalName: str | None = None
    PerformanceId: str | None = None
    ISIN: str | None = None
    CurrencyId: str | None = None
    CUSIP: str | None = None
    CountryId: str | None = None
    SecurityName: str | None = None
    Weighting: float | None = None
    IndustryId: int | None = None
    MarketValue: float | None = None
    GlobalSectorId: str | None = None
    NumberOfShare: float | None = None
    ShareChange: float | None = None
    MaturityDate: date | None = None
    LocalCurrencyCode: str | None = None
    SecondarySectorId: str | None = None
    GICSIndustryId: str | None = None


class FundSnapshotHoldingAggregate(ResponseBase):
    NumberOfHolding: int | None = None
    SalePosition: str | None = None
    HoldingsType: str | None = None


class FundSnapshotPortfolio(ResponseBase):
    Date: datetime | None = None
    SuppressionExpiration: datetime | None = None
    ReleaseStatisticsDate: datetime | None = None
    ReleaseTopHoldingDate: datetime | None = None
    TopNcount: int | None = None
    CurrencyId: str | None = None
    Statistics: str | None = None
    Holdings: str | None = None
    Id: int | None = None

    TotalMarketValues: list[FundSnapshotMarketValue] = Field(default_factory=list)
    AssetAllocations: list[FundSnapshotBreakdown] = Field(default_factory=list)
    AssetAllocationBreakdown: list[FundSnapshotBreakdown] = Field(default_factory=list)
    SpecialBreakdown: list[FundSnapshotBreakdown] = Field(default_factory=list)
    RegionalExposure: list[FundSnapshotBreakdown] = Field(default_factory=list)
    MarketCapitalBreakdown: list[FundSnapshotBreakdown] = Field(default_factory=list)
    StyleBoxBreakdown: list[FundSnapshotBreakdown] = Field(default_factory=list)
    GlobalStockSectorBreakdown: list[FundSnapshotBreakdown] = Field(default_factory=list)
    IndustryGroupBreakdown: list[FundSnapshotBreakdown] = Field(default_factory=list)
    CashBreakdown: list[FundSnapshotBreakdown] = Field(default_factory=list)

    GlobalBondSectorBreakdownLevel1: list[FundSnapshotBreakdown] = Field(default_factory=list)
    GlobalBondSectorBreakdownLevel2: list[FundSnapshotBreakdown] = Field(default_factory=list)
    GlobalBondSectorBreakdownLevel3: list[FundSnapshotBreakdown] = Field(default_factory=list)

    MaturityRange: list[FundSnapshotBreakdown] = Field(default_factory=list)
    CouponRange: list[FundSnapshotBreakdown] = Field(default_factory=list)
    CreditQualityBreakdown: list[FundSnapshotBreakdown] = Field(default_factory=list)
    CountryExposure: list[FundSnapshotBreakdown] = Field(default_factory=list)

    EquityStatistics: FundSnapshotEquityStatistics | None = None
    BondStatistics: FundSnapshotBondStatistics | None = None

    PortfolioHoldings: list[FundSnapshotPortfolioHolding] = Field(default_factory=list)
    HoldingAggregates: list[FundSnapshotHoldingAggregate] = Field(default_factory=list)


class FundSnapshotBenchmark(ResponseBase):
    Id: str | None = None
    GlobalAssetClassId: str | None = None
    Type: str | None = None
    Name: str | None = None

    TrailingPerformance: list[FundSnapshotPerformance] = Field(default_factory=list)
    HistoricalPerformanceSeries: list[FundSnapshotPerformance] = Field(default_factory=list)
    GrowthOf10K: list[FundSnapshotGrowthOf10K] = Field(default_factory=list)
    Portfolios: list[FundSnapshotPortfolio] = Field(default_factory=list)


class FundSnapshotFundBenchmark(ResponseBase):
    Id: str | None = None
    Name: str | None = None
    Weighting: float | None = None


class FundSnapshotKID(ResponseBase):
    SRI: int | None = None


class FundSnapshotOverallRating(ResponseBase):
    Date: date | None = None
    AnalystDrivenPercentage: float | None = None
    RatingNumber: int | None = None
    RatingText: str | None = None


class FundSnapshotMedalistRating(ResponseBase):
    OverallRating: FundSnapshotOverallRating | None = None


class FundSnapshotResearch(ResponseBase):
    MedalistRating: FundSnapshotMedalistRating | None = None


class FundSnapshotFundAttributes(ResponseBase):
    UCITS: str | None = None


class FundSnapshotAssetClass(ResponseBase):
    Id: str | None = None
    Name: str | None = None


class FundSnapshotResponse(ResponseBase):
    dbgtime: str | None = None
    Id: str | None = None
    HasPriceEntitlement: bool | None = None
    InceptionDate: datetime | None = None
    Isin: str | None = None
    InvestmentType: str | None = None
    IncomeDistribution: str | None = None
    BrandingCompanyId: str | None = None
    BrandingCompanyName: str | None = None
    Type: str | None = None
    Name: str | None = None
    LegalName: str | None = None

    FundAttributes: FundSnapshotFundAttributes | None = None
    NetAssetValues: list[FundSnapshotNetAssetValue] = Field(default_factory=list)

    CompanyName: str | None = None
    Domicile: str | None = None
    RealtimeId: str | None = None
    NetChange: float | None = None
    NetChangePercent: float | None = None
    OngoingCharge: str | None = None

    CollectedSRRI: FundSnapshotSRRI | None = None
    CalculatedSRRI: FundSnapshotSRRI | None = None

    DividendDistributionFrequency: str | None = None
    PreviousClose: float | None = None
    Rolling52WeekHigh: float | None = None
    Rolling52WeekHighDate: datetime | None = None
    Rolling52WeekLow: float | None = None
    Rolling52WeekLowDate: datetime | None = None

    YieldHistory: FundSnapshotYieldHistory | None = None
    TradingCurrency: FundSnapshotCurrency | None = None
    Currency: FundSnapshotCurrency | None = None
    CategoryBroadAssetClass: FundSnapshotAssetClass | None = None

    RiskAndRating: list[FundSnapshotRiskRating] = Field(default_factory=list)
    PurchaseDetails: list[FundSnapshotPurchaseDetails] = Field(default_factory=list)

    LastPrice: FundSnapshotLastPrice | None = None
    LegalStructure: str | None = None
    FiscalYearEndMonth: int | None = None
    ManagementFee: float | None = None
    ActualManagementFee: float | None = None
    PerformanceFee: float | None = None

    AdvisorCompanies: list[FundSnapshotCompany] = Field(default_factory=list)
    ProviderCompany: FundSnapshotCompany | None = None
    AdministratorCompany: FundSnapshotCompany | None = None

    ManagerList: list[FundSnapshotManager] = Field(default_factory=list)
    Documents: list[dict] = Field(default_factory=list)

    TrailingPerformance: list[FundSnapshotPerformance] = Field(default_factory=list)
    RiskStatistics: list[FundSnapshotRiskStatistics] = Field(default_factory=list)
    HistoricalPerformanceSeries: list[FundSnapshotPerformance] = Field(default_factory=list)
    GrowthOf10K: list[FundSnapshotGrowthOf10K] = Field(default_factory=list)

    Benchmark: list[FundSnapshotBenchmark] = Field(default_factory=list)
    FundBenchmark: list[FundSnapshotFundBenchmark] = Field(default_factory=list)
    Portfolios: list[FundSnapshotPortfolio] = Field(default_factory=list)

    KID: FundSnapshotKID | None = None
    Research: FundSnapshotResearch | None = None

class FundStarRatingAscFund(ResponseBase):
    calendarYearFlow: float | None = None
    netAsset: float | None = None
    fundShareClassId: str | None = None
    mstarRating: str | None = None
    overallMorningstarRating: str | None = None
    name: str | None = None
    returnEndDate: datetime | None = None
    ePUsedFor3YearReturn: int | None = None
    trailing3YearReturn: float | None = None
    trailing3YearReturnRank: str | None = None
    secId: str | None = None
    securityType: str | None = None


class FundStarRatingAscResponse(ResponseBase):
    StarRatingFund: list[FundStarRatingAscFund] = Field(default_factory=list)

    footerFundFlowDate: datetime | None = None
    footerReturnDate: datetime | None = None
    currency: str | None = None
    secId: str | None = None
    securityType: str | None = None
    userType: str | None = None

class FundStarRatingDescResponse(ResponseBase):
    StarRatingFund: list[FundStarRatingAscFund] = Field(default_factory=list)

    footerFundFlowDate: datetime | None = None
    footerReturnDate: datetime | None = None
    currency: str | None = None
    secId: str | None = None
    securityType: str | None = None
    userType: str | None = None

class FundStrategyPreviewPerformance(ResponseBase):
    year: int | None = None
    returnData: list = Field(default_factory=list)
    trailingReturn: float | None = None
    epUsed: str | None = None


class FundStrategyPreviewDataInCard(ResponseBase):
    name: str | None = None
    secId: str | None = None
    securityType: str | None = None
    fundShareClassId: str | None = None
    APIRCode: str | None = None
    ticker: str | None = None
    domicileCountryId: str | None = None
    isin: str | None = None
    baseCurrencyId: str | None = None

    overallMorningstarRating: str | None = None
    epUsedForOverallRating: str | None = None
    ratingEndDate: datetime | None = None
    analystRating: str | None = None
    medalistRating: str | None = None
    analystRatingEndDate: datetime | None = None

    annualReportManagementExpenseRatio: float | None = None
    semiAnnualReportManagementExpenseRatio: float | None = None
    semiAnnualReportDate: datetime | None = None
    indiaMonthlyReportNetExpenseRatio: float | None = None
    annualReportNetExpenseRatio: float | None = None
    indiaMonthlyReportDate: datetime | None = None
    adjustExpenseRatio: float | None = None
    expenseRatio: float | None = None

    maximumFrontLoad: float | None = None
    maximumDeferredLoad: float | None = None
    annualReportDate: datetime | None = None
    lastShareClassNetAsset: float | None = None
    minimumInitialInvestment: float | None = None
    indirectCostRatio: float | None = None
    ongoingCharge: float | None = None
    performanceFee: float | None = None
    shareClassWithoutRetrocession: str | None = None
    yield12Month: float | None = None
    secYield: float | None = None

    closedToAllInvestors: str | None = None
    closedToNewInvestors: str | None = None
    availableFor529Only: str | None = None
    indirectUseOnly: str | None = None
    institutionalOnly: str | None = None
    qualifiedInvestment: str | None = None

    returnEndDate: datetime | None = None
    trailing1YearReturn: float | None = None
    trailing3YearReturn: float | None = None
    trailing5YearReturn: float | None = None
    trailing10YearReturn: float | None = None

    epUsedFor1YearReturn: str | None = None
    epUsedFor3YearReturn: str | None = None
    epUsedFor5YearReturn: str | None = None
    epUsedFor10YearReturn: str | None = None

    inceptionDate: datetime | None = None
    actual12b1: float | None = None
    FundShareClassTypeName: str | None = None
    FundShareClassTypeId: str | None = None
    MorningstarFeeLevel: str | None = None
    MorningstarFeeLevelGroup: str | None = None
    Status: str | None = None

    FundSizeCashFlowForYear: str | None = None
    maximumManagementFee: str | None = None
    MorningstarTotalCostRatioPDS: float | None = None
    PerformanceFeeCostsPDS: float | None = None
    TotalCostsIncRecoveredCosts: float | None = None
    totalCostReportingEffectiveDate: datetime | None = None
    symbol: str | None = None
    fundExpensesRatio: float | None = None


class FundStrategyPreviewShareClass(ResponseBase):
    fundSimplePerformance: list[FundStrategyPreviewPerformance] = Field(default_factory=list)
    dataInCard: FundStrategyPreviewDataInCard | None = None


class FundStrategyPreviewResponse(ResponseBase):
    shareClassList: list[FundStrategyPreviewShareClass] = Field(default_factory=list)
    template: str | None = None
    fundSubType: str | None = None

class FundSustainabilityRating(ResponseBase):
    Date: datetime | None = None
    SustainabilityFundQuintile: int | None = None
    SustainabilityFundQuintileDesc: str | None = None


class FundSustainabilityCarbonScore(ResponseBase):
    Date: datetime | None = None
    LowCarbonDesignation: str | None = None
    CarbonRiskClassification: str | None = None
    CarbonRiskScore: float | None = None
    CarbonExposureScore: float | None = None
    CarbonManagementScore: float | None = None
    CarbonOperationsRisk: float | None = None
    CarbonProductsAndServicesRisk: float | None = None
    StrandedAssetsRisk: float | None = None

    PercentOfAUMWithNegligibleCarbonRisk: float | None = None
    PercentOfAUMWithLowCarbonRisk: float | None = None
    PercentOfAUMWithMediumCarbonRisk: float | None = None
    PercentOfAUMWithHighCarbonRisk: float | None = None
    PercentOfAUMWithSevereCarbonRisk: float | None = None

    OilSandsExtractionInvolvement: float | None = None
    ArcticOilAndGasExplorationInvolvement: float | None = None
    FossilFuelInvolvement: float | None = None
    CarbonSolutionsInvolvement: float | None = None
    ThermalCoalPowerGenerationInvolvement: float | None = None
    ThermalCoalExtractionInvolvement: float | None = None
    OilAndGasGenerationInvolvement: float | None = None
    OilAndGasProductionInvolvement: float | None = None
    OilAndGasProductsAndServiceInvolvement: float | None = None
    HistoricCarbonRiskScore: float | None = None


class FundSustainabilityProductInvolvement(ResponseBase):
    Date: datetime | None = None
    AbortiveContraceptivesStemCell: float | None = None
    AdultEntertainment: float | None = None
    Alcohol: float | None = None
    AnimalTesting: float | None = None
    ControversialWeapons: float | None = None
    FurAndSpecialtyLeather: float | None = None
    Gambling: float | None = None
    GMO: float | None = None
    MilitaryContracting: float | None = None
    Nuclear: float | None = None
    PalmOil: float | None = None
    Pesticides: float | None = None
    SmallArms: float | None = None
    ThermalCoal: float | None = None
    Tobacco: float | None = None


class FundSustainabilityRatingAndScore(ResponseBase):
    Date: datetime | None = None
    SustainabilityRatingDate: datetime | None = None
    SustainabilityRating: int | None = None
    SustainabilityScore: float | None = None
    SustainabilityPercentRank: int | None = None
    SustainabilityAbsoluteRank: int | None = None
    HistoricalSustainabilityScore: float | None = None

    EnvironmentalScore: float | None = None
    SocialScore: float | None = None
    GovernanceScore: float | None = None

    PercentAUMCoveredESG: float | None = None
    NumberOfSecuritiesScoredESG: int | None = None
    PercentAUMCoveredControversy: float | None = None
    NumberOfSecuritiesScoredControversy: int | None = None
    NumberOfSecuritiesNotScoredControversy: int | None = None

    PercentAUMWithLow: float | None = None
    PercentAUMWithBelowAverage: float | None = None
    PercentAUMWithAverage: float | None = None
    PercentAUMWithAboveAverage: float | None = None
    PercentAUMWithHigh: float | None = None


class FundSustainabilityInvestment(ResponseBase):
    Overall: str | None = None
    Date: date | None = None
    GeneralESGInvestment: str | None = None
    InvolvedInHealthyEcosystems: str | None = None
    InvolvedInHumanDevelopment: str | None = None
    InvolvedInResourceSecurity: str | None = None
    InvolvedInBasicNeeds: str | None = None


class FundSustainabilityEmploysExclusions(ResponseBase):
    Overall: str | None = None
    UsesNormsBasedScreening: str | None = None
    ExcludesAbortionStemCells: str | None = None
    ExcludesAdultEntertainment: str | None = None
    ExcludesAlcohol: str | None = None
    ExcludesAnimalTesting: str | None = None
    ExcludesControversialWeapons: str | None = None
    ExcludesFurSpecialtyLeather: str | None = None
    ExcludesGambling: str | None = None
    ExcludesGMOs: str | None = None
    ExcludesMilitaryContracting: str | None = None
    ExcludesNuclear: str | None = None
    ExcludesPalmOil: str | None = None
    ExcludesPesticides: str | None = None
    ExcludesSmallArms: str | None = None
    ExcludesThermalCoal: str | None = None
    ExcludesTobacco: str | None = None
    ExcludesOther: str | None = None
    ExcludesFossilFuel: str | None = None


class FundSustainabilityESG(ResponseBase):
    SustainabilityDate: datetime | None = None
    SustainabilityRank: int | None = None
    EnvironmentalScore: float | None = None
    SocialScore: float | None = None
    GovernanceScore: float | None = None
    RawSustainabilityScore: float | None = None
    AUMCoverage: float | None = None

    SustainabilityRating: FundSustainabilityRating | None = None
    CarbonScore: FundSustainabilityCarbonScore | None = None
    ProductInvolvement: FundSustainabilityProductInvolvement | None = None
    RatingAndScore: FundSustainabilityRatingAndScore | None = None
    SustainableInvestment: FundSustainabilityInvestment | None = None
    EmploysExclusions: FundSustainabilityEmploysExclusions | None = None


class FundSustainabilityBenchmark(ResponseBase):
    Id: str | None = None
    GlobalAssetClassId: str | None = None
    Type: str | None = None
    Name: str | None = None


class FundSustainabilityResponse(ResponseBase):
    dbgtime: str | None = None
    Id: str | None = None
    Isin: str | None = None
    Name: str | None = None

    ESG: FundSustainabilityESG | None = None
    Benchmark: list[FundSustainabilityBenchmark] = Field(default_factory=list)

class FundTaxesResponse(ResponseBase):

    categoryEndDate: datetime | None = None
    returnEndDate: datetime | None = None

    trailing1YearTaxCostRatio: float | None = None
    trailing3YearTaxCostRatio: float | None = None
    trailing5YearTaxCostRatio: float | None = None
    trailing10YearTaxCostRatio: float | None = None
    trailing15YearTaxCostRatio: float | None = None
    sinceInceptionTaxCostRatio: float | None = None

    potentialCapitalGain: float | None = None

    trailing1YearTaxCostRatioCategory: float | None = None
    trailing3YearTaxCostRatioCategory: float | None = None
    trailing5YearTaxCostRatioCategory: float | None = None
    trailing10YearTaxCostRatioCategory: float | None = None
    trailing15YearTaxCostRatioCategory: float | None = None
    sinceInceptionTaxCostRatioCategory: float | None = None

    priceTemplate: str | None = None

class FundTrailingReturnResponse(ResponseBase):
    columnDefs: list[str] = Field(default_factory=list)

    hasDailyData: bool | None = None
    investorRankApplicable: bool | None = None
    adjustedTaxReturnApplicable: bool | None = None
    duration: str | None = None

    totalReturnNAV: list[str | None] = Field(default_factory=list)
    netReturn: list[float | None] = Field(default_factory=list)
    netOfFeesReturn: list[float | None] = Field(default_factory=list)
    totalReturnNavEPFlag: list[bool] = Field(default_factory=list)
    totalReturnPrice: list[str | None] = Field(default_factory=list)

    totalReturnCategory: list[float | None] = Field(default_factory=list)
    totalReturnCategoryNew: list[float | None] = Field(default_factory=list)
    totalReturnCategoryPrice: list[float | None] = Field(default_factory=list)
    totalReturnCategoryEPFlag: list[bool] = Field(default_factory=list)

    fundNumber: list[int | None] = Field(default_factory=list)
    fundNumberPrice: list[int | None] = Field(default_factory=list)

    totalReturnIndex: list[float | None] = Field(default_factory=list)
    totalReturnIndexNew: list[float | None] = Field(default_factory=list)

    returnRank: list[int | None] = Field(default_factory=list)
    returnMarketPriceRank: list[int | None] = Field(default_factory=list)
    extendedPerformanceFlag: list[bool] = Field(default_factory=list)

    investorReturn: list[float | None] = Field(default_factory=list)
    investorReturnRank: list[int | None] = Field(default_factory=list)

    taxAdjustedReturn: list[float | None] = Field(default_factory=list)
    taxAdjustedReturnRank: list[int | None] = Field(default_factory=list)
    taxCostRatio: list[float | None] = Field(default_factory=list)

    categoryName: str | None = None
    indexName: str | None = None
    name: str | None = None

    overallMorningstarRating: int | None = None
    morningstarRatingFor3Year: int | None = None
    morningstarRatingFor5Year: int | None = None
    morningstarRatingFor10Year: int | None = None

    ePUsedForOverallRating: bool | None = None
    ePUsedFor3YearRating: bool | None = None
    ePUsedFor5YearRating: bool | None = None
    ePUsedFor10YearRating: bool | None = None

    fundReturnDate: datetime | None = None
    fundPriceReturnDate: datetime | None = None
    ratingDate: datetime | None = None
    categoryDate: datetime | None = None
    indexDate: datetime | None = None
    fundInvestorDate: datetime | None = None

    indexId: str | None = None

    isDailyData: bool | None = None
    isMonthlyData: bool | None = None
    isQuarterlyData: bool | None = None

    inceptionDate: datetime | None = None
    potentialCapitalGainsExposure: float | None = None
    startDate: datetime | None = None

    cur: str | None = None
    isUKCefTemplateAvailable: bool | None = None
    restructureDate: datetime | None = None
