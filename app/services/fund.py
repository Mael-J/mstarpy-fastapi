import mstarpy as ms
from functools import lru_cache

class FundService:

    def __init__(self, session: ms.MorningstarSession):
        self.session = session
        self._fund_cache = {}

    @staticmethod
    @lru_cache(maxsize=128)
    def _get_cached_fund(fund_name: str, session):
        return ms.Funds(
            fund_name,
            session=session
        )

    def get_fund_instance(self, fund_name: str):
        return self._get_cached_fund(
            fund_name,
            self.session
        )


    
    def get_fund_name(self, fund_name: str):
        """Get the name of the fund."""
        fund = self.get_fund_instance(fund_name)

        return {"fund_name": fund.name, "fund_code": fund.code, "fund_isin": fund.isin}

    def get_fund_allocation_map(self, fund_name: str):
        """Get the allocation map of the fund."""

        return self.get_fund_instance(fund_name).allocationMap()

    def get_fund_allocation_weighting(self, fund_name: str):
        """Get the allocation weighting of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return self.get_fund_instance(fund_name).allocationWeighting()   

    def get_fund_analyst_rating(self, fund_name: str):
        """Get the analyst rating of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.analystRating()

    def get_fund_analyst_rating_top_funds(self, fund_name: str):
        """Get the top funds based on analyst rating."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.analystRatingTopFunds()
    
    def get_fund_analyst_rating_top_funds_up_down(self, fund_name: str):
        """Get the top funds up/down based on analyst rating."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.analystRatingTopFundsUpDown()
    
    def get_fund_carbon_metrics(self, fund_name: str):
        """Get the carbon metrics of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.carbonMetrics()

    def get_fund_cost_illustration(self, fund_name: str):
        """Get the cost illustration of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.costIllustration()
    
    def get_fund_cost_projection(self, fund_name: str):
        """Get the cost projection of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.costProjection()
    
    def get_fund_coupon_range(self, fund_name: str):
        """Get the coupon range of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.couponRange()

    def get_fund_credit_quality(self, fund_name: str):
        """Get the credit quality of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.creditQuality()

    def get_fund_distribution(self, fund_name: str):
        """Get the distribution of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.distribution("annual")
    
    def get_fund_download_document(self, code: str, lang: str, doc_type: str, doc_lang: str):
        """Download a document related to the fund."""
        fund = ms.Funds(
            code,
            session=self.session
        )

        return fund.downloadDocument(lang, doc_type, doc_lang)

    def get_fund_equity_style(self, fund_name: str):
        """Get the equity style of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.equityStyle()

    def get_fund_equity_style_box_history(self, fund_name: str):
        """Get the equity style box history of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.equityStyleBoxHistory()

    def get_fund_esg_data(self, fund_name: str):
        """Get the ESG data of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.esgData()

    def get_fund_esg_risk(self, fund_name: str):
        """Get the ESG risk of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.esgRisk()

    def get_fund_factor_profile(self, fund_name: str):
        """Get the factor profile of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.factorProfile()

    def get_fund_fee_level(self, fund_name: str):
        """Get the fee level of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.feeLevel()

    def get_fund_fee_mifid(self, fund_name: str):
        """Get the MiFID fee of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.feeMifid()

    def get_fund_financial_metrics(self, fund_name: str):
        """Get the financial metrics of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.financialMetrics()
    
    def get_fund_fixed_income_style(self, fund_name: str):
        """Get the fixed income style of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.fixedIncomeStyle()

    def get_fund_fixed_income_style_box_history(self, fund_name: str):
        """Get the fixed income style box history of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.fixedIncomeStyleBoxHistory()

    def get_fund_document_information(self, fund_name: str, language: str = "fr"):
        """Get the document information of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.getDocumentInformation(language)

    def get_fund_graph_data(self, fund_name: str):
        """Get the graph data of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.graphData()

    def get_fund_historical_data(self, fund_name: str):
        """Get the historical data of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.historicalData()

    def get_fund_historical_expenses(self, fund_name: str):
        """Get the historical expenses of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.historicalExpenses()

    def get_fund_historical_rating(self, fund_name: str):
        """Get the historical rating of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.historicalRating()
    

    def get_fund_investment_fee(self, fund_name: str):
        """Get the investment fee of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.investmentFee()

    
    def get_fund_investment_lookup(self, fund_name: str):
        """Get the investment lookup of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.investmentLookup()

    def get_fund_investment_strategy(self, fund_name: str):
        """Get the investment strategy of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.investmentStrategy()

    def get_fund_market_capitalization(self, fund_name: str):
        """Get the market capitalization of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.marketCapitalization()

    def get_fund_maturity_schedule(self, fund_name: str):
        """Get the maturity schedule of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.maturitySchedule()

    def get_fund_max_draw_down(self, fund_name: str):
        """Get the maximum draw down of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.maxDrawDown()

    def get_fund_medalist_comparables(self, fund_name: str):
        """Get the medalist comparables of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.medaListComparables()

    def get_fund_meta_data(self, fund_name: str):
        """Get the meta data of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.metaData()
    def get_fund_morningstar_analyst(self, fund_name: str):
        """Get the Morningstar analyst of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.morningstarAnalyst()

    def get_fund_morningstar_opinion(self, fund_name: str):
        """Get the Morningstar opinion of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.morningstarOpinion()

    def get_fund_multi_level_fixed_income_data(self, fund_name: str):
        """Get the multi-level fixed income data of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.multiLevelFixedIncomeData()
    def get_fund_nav(self, fund_name: str, start_date: str, end_date: str):
        """Get the NAV of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.nav(start_date, end_date)
    
    def get_fund_other_fee(self, fund_name: str):
        """Get the other fee of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.otherFee()

    def get_fund_ownership_zone(self, fund_name: str):
        """Get the ownership zone of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.ownershipZone()

    def get_fund_parent_medal(self, fund_name: str):
        """Get the parent medal of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.parentMedal()

    def get_fund_parent_mstar_rating(self, fund_name: str):
        """Get the parent Morningstar rating of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.parentMedaListRating()

    def get_fund_parent_rating_recent_change(self, fund_name: str):
        """Get the parent rating recent change of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.parentRatingRecentChange()

    def get_fund_parent_summary(self, fund_name: str):
        """Get the parent summary of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.parentSummary()


    def get_fund_people(self, fund_name: str):
        """Get the people of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.people()

    def get_fund_performance_table(self, fund_name: str):
        """Get the performance table of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.performanceTable()
    
    def get_fund_position(self, fund_name: str):
        """Get the position of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.position()
    
    def get_fund_product_involvement(self, fund_name: str):
        """Get the product involvement of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.productInvolvement()
    
    def get_fund_proxy_voting_management(self, fund_name: str):
        """Get the proxy voting management of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.proxyVotingManagement()

    def get_fund_proxy_voting_share_holder(self, fund_name: str):
        """Get the proxy voting share holder of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.proxyVotingShareHolder()

    def get_fund_quote(self, fund_name: str):
        """Get the quote of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.quote()

    def get_fund_regional_sector(self, fund_name: str):
        """Get the regional sector of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.regionalSector()

    def get_fund_regional_sector_include_countries(self, fund_name: str):
        """Get the regional sector including countries of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.regionalSectorIncludeCountries()

    def get_fund_risk_return_scatterplot(self, fund_name: str):
        """Get the risk return scatterplot of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.riskReturnScatterplot()

    def get_fund_risk_return_summary(self, fund_name: str):
        """Get the risk return summary of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.riskReturnSummary()

    def get_fund_risk_score(self, fund_name: str):
        """Get the risk score of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.riskScore()

    def get_fund_risk_volatility(self, fund_name: str):
        """Get the risk volatility of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.riskVolatility()
    def get_fund_sales_fees(self, fund_name: str):
        """Get the sales fees of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.salesFees()
    def get_fund_sector(self, fund_name: str):
        """Get the sector of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.sector()
    def get_fund_snapshot(self, fund_name: str):
        """Get the snapshot of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.snapshot()
    def get_fund_star_rating_fund_asc(self, fund_name: str):
        """Get the star rating fund ascending of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.starRatingFundAsc()

    def get_fund_star_rating_fund_desc(self, fund_name: str):
        """Get the star rating fund descending of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.starRatingFundDesc()
    
    def get_fund_strategy_preview(self, fund_name: str):
        """Get the strategy preview of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.strategyPreview()

    def get_fund_sustainability(self, fund_name: str):
        """Get the sustainability of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.sustainability()

    def get_fund_taxes(self, fund_name: str):
        """Get the taxes of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.taxes()

    def get_fund_trailing_return(self, fund_name: str):
        """Get the trailing return of the fund."""
        fund = ms.Funds(
            fund_name,
            session=self.session
        )

        return fund.trailingReturn()
   