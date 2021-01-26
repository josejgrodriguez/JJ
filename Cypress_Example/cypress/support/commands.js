Cypress.Commands.add('getTitle',()=>{
    if (!cy.title().should('eq','Amaris Consulting - Your stepping stone')) {
        console.log('This is not Home Page of Amaris,' +
                 " current page is: " + cy.title())
    }
})