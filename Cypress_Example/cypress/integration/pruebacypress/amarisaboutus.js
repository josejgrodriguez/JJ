describe('Home page Amaris',()=>{
    before(()=>{
        cy.visit('https://www.amaris.com')
    })
    it('Click Button About Us',()=>{
        //This command is custom from getTitle function in ./support/commands.js file
        cy.getTitle();
        //*********************************************** */
        
        let aboutusbutton = cy.get("a[class='button-text'][href='/about-us']")
    
        cy.get("a[class='button-text'][href='/about-us']")
        if(aboutusbutton.should('not.eq',null)){
         aboutusbutton.then((button)=>{
             const count = button.length
             expect(parseInt(count)).to.eq(1)
         }).as('counter')//This Alias takes the result of then command and assign a value to reuse it
         cy.get('@counter').click()//Here re use counter alias
         }
    });
});