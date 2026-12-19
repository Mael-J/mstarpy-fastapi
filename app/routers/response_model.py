from pydantic import BaseModel, Field, ConfigDict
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
    investmentId: str | None = None
    eSGIncorporation: str | None = None
    eSGEngagement: str | None = None
    genderDiversity: str | None = None
    lowCarbonFossilFuelFree: str | None = None
    communityDevelopment: str | None = None
    environmental: str | None = None
    otherImpactThemes: str | None = None
    renewableEnergy: str | None = None
    waterFocused: str | None = None
    generalEnvironmentalSector: str | None = None
    sustainableInvestmentOverall: str | None = None
    eSGFundOverall: str | None = None
    impactFundOverall: str | None = None
    environmentalSectorOverall: str | None = None
    createdOn: str | None = None
    lastUpdateDate: str | None = None
    usesNormsBasedScreening: str | None = None
    excludesAbortionStemCells: str | None = None
    excludesAdultEntertainment: str | None = None
    excludesAlcohol: str | None = None
    excludesAnimalTesting: str | None = None
    excludesControversialWeapons: str | None = None
    excludesFurSpecialtyLeather: str | None = None
    excludesGambling: str | None = None
    excludesGMOs: str | None = None
    excludesMilitaryContracting: str | None = None
    excludesNuclear: str | None = None
    excludesPalmOil: str | None = None
    excludesPesticides: str | None = None
    excludesSmallArms: str | None = None
    excludesThermalCoal: str | None = None
    excludesTobacco: str | None = None
    excludesOther: str | None = None
    employsExclusionsOverall: str | None = None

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
    sustainabilityFundQuintile: int
    fundHistoryAvgSustainabilityScore: float
    fundSustainabilityScore: float
    historicalSustainabilityScoreGlobalCategoryAverage: float
    historicalSovereignSustainabilityScore: float | None = None
    portfolioSovereignSustainabilityScore: float | None = None
    historicalSovereignSustainabilityCategoryAverage: float
    percentAUMCoveredESG: float
    sovereignSustainabilityRatingPercentOfEligiblePortfolioCovered: float | None = None
    globalCategoryName: str
    categoryRankDate: str
    portfolioDateSustainabilityRating: str
    categoryId: str
    portfolioDate: str
    carbon: Carbon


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
    Mifid: Mifid
    CollectedSRRI: CollectedSRRI
    Kid: KID = Field(alias="KID")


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
    date: datetime
    value: float | None = None


class GraphData(ResponseBase):
    fund: list[DataPoint]
    index: list[DataPoint]
    category: list[DataPoint]


class ManagerChange(ResponseBase):
    date: datetime
    value: str


class Growth10KReturnData(ResponseBase):
    label: str
    endDate: datetime
    datum: list[str | None]
    epFlag: list[bool]


class PerformanceTable(ResponseBase):
    columnDefs: list[str]
    growth10KReturnData: list[Growth10KReturnData]


class CurrentValue(ResponseBase):
    type: Literal["fund", "index", "category"]
    name: str | None = None
    baseCurrency: str
    currentValue: float
    currentSymbol: str


class FundHistoricalDataResponse(ResponseBase):
    userType: str
    baseCurrency: str
    asOfDate: datetime
    startDate: datetime

    categoryName: str
    indexName: str

    graphData: GraphData
    fundFlowData: list[DataPoint]
    managerChange: list[ManagerChange]

    table: PerformanceTable
    currentValues: list[CurrentValue]

    instrumentId: str
    fundFlowQuarterlyData: list[DataPoint]

    isLimitAgeData: bool
    cur: str
    isUKCefAvailable: bool
    template: str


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
    kiidOngoingCharge: float
    kiidOngoingChargeDate: datetime
    ongoingCost: float
    performanceFee: float | None = None
    managementFee: float
    transactionFee: float
    distributionFee: float

class EstimatedInvestmentFee(ResponseBase):
    ongoingCost: float
    performanceFee: float | None = None
    managementFee: float
    transactionFee: float
    distributionFee: float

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